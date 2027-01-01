#!/usr/bin/env python3
"""
Zero-dependency Minecraft 1.21.x Save Forensic Verifier
-------------------------------------------------------
Directly parses binary NBT (level.dat, playerdata/*.dat), Anvil region chunks
(world/region/*.mca, world/entities/*.mca), and server-generated JSON stats
and advancements inside a zipped world save (e.g. Orange-Bay-Chestnut-Save.zip).

Usage:
    python scripts/verify_save.py path/to/Orange-Bay-Together.zip
"""

import gzip
import hashlib
import io
import json
import struct
import sys
import uuid
import zipfile
from pathlib import Path

# The calf in the Day 18 save has grown up. Match its permanent identifier,
# since a different calf can be younger or closer to the sign in the next save.
MALT_UUID = "e5673769-4ae6-4283-8984-3ea439c50740"


def read_nbt(buf: bytes) -> dict:
    f = io.BytesIO(buf)

    def r(fmt: str):
        return struct.unpack(fmt, f.read(struct.calcsize(fmt)))[0]

    def r_str() -> str:
        length = r(">H")
        return f.read(length).decode("utf-8", errors="replace")

    def r_tag(tag_type: int):
        if tag_type == 1:
            return r(">b")
        if tag_type == 2:
            return r(">h")
        if tag_type == 3:
            return r(">i")
        if tag_type == 4:
            return r(">q")
        if tag_type == 5:
            return r(">f")
        if tag_type == 6:
            return r(">d")
        if tag_type == 7:
            length = r(">i")
            return f.read(length)
        if tag_type == 8:
            return r_str()
        if tag_type == 9:
            elem_type = r(">b")
            length = r(">i")
            return [r_tag(elem_type) for _ in range(length)]
        if tag_type == 10:
            compound = {}
            while True:
                nt = r(">b")
                if nt == 0:
                    break
                name = r_str()
                compound[name] = r_tag(nt)
            return compound
        if tag_type == 11:
            length = r(">i")
            return list(struct.unpack(f">{length}i", f.read(4 * length)))
        if tag_type == 12:
            length = r(">i")
            return list(struct.unpack(f">{length}q", f.read(8 * length)))
        raise ValueError(f"Unsupported NBT tag type: {tag_type}")

    root_type = r(">b")
    if root_type == 0:
        return {}
    _root_name = r_str()
    return r_tag(root_type)


def parse_mca_chunks(data: bytes) -> list:
    import zlib

    chunks = []
    for i in range(1024):
        loc = struct.unpack(">I", data[i * 4 : (i + 1) * 4])[0]
        if loc == 0:
            continue
        offset = (loc >> 8) * 4096
        if offset + 5 > len(data):
            continue
        length = struct.unpack(">I", data[offset : offset + 4])[0]
        compression = data[offset + 4]
        raw = data[offset + 5 : offset + 4 + length]
        if compression == 2:
            decoded = zlib.decompress(raw)
        elif compression == 1:
            decoded = gzip.decompress(raw)
        else:
            continue
        chunks.append(read_nbt(decoded))
    return chunks


def offline_uuid(username: str) -> str:
    digest = bytearray(hashlib.md5(f"OfflinePlayer:{username}".encode("utf-8")).digest())
    digest[6] = (digest[6] & 0x0F) | 0x30
    digest[8] = (digest[8] & 0x3F) | 0x80
    return str(uuid.UUID(bytes=bytes(digest)))


def int_array_to_uuid(arr: list) -> str:
    return str(uuid.UUID(bytes=struct.pack(">4i", *arr)))


def find_world_prefix(namelist: list) -> str:
    for name in namelist:
        if name.endswith("/world/level.dat"):
            return name[: -len("level.dat")]
        if name == "world/level.dat":
            return "world/"
    raise FileNotFoundError("Could not locate world/level.dat inside archive.")


def verify_archive(zip_path: Path) -> None:
    print(f"=== Forensic Verification: {zip_path.name} ===\n")
    with zipfile.ZipFile(zip_path) as z:
        names = z.namelist()
        wprefix = find_world_prefix(names)

        # 1. World metadata
        lvl = read_nbt(gzip.decompress(z.read(wprefix + "level.dat"))).get("Data", {})
        ver = lvl.get("Version", {})
        ticks = lvl.get("Time", 0)
        day_time = lvl.get("DayTime", 0)
        print("[1] World Metadata (level.dat)")
        print(f"    LevelName  : {lvl.get('LevelName')}")
        print(f"    MC Version : {ver.get('Name')} (DataVersion {ver.get('Id')})")
        print(f"    Difficulty : {lvl.get('Difficulty')} (2 = Normal)")
        print(f"    Seed       : {lvl.get('WorldGenSettings', {}).get('seed')}")
        print(f"    Play Time  : {ticks:,} ticks ({ticks / 20 / 60:.1f} min)")
        print(f"    In-Game Day: Day {day_time // 24000}, tick {day_time % 24000}\n")

        # 2. Player stats & advancements
        known_uuids = {
            offline_uuid("Dot"): "Dot",
            offline_uuid("GeminiCat"): "GeminiCat",
        }
        print("[2] Server-Recorded Player Statistics & Advancements")
        for sf in sorted(n for n in names if n.startswith(wprefix + "stats/") and n.endswith(".json")):
            uid = Path(sf).stem
            label = known_uuids.get(uid, uid)
            st = json.loads(z.read(sf)).get("stats", {})
            custom = st.get("minecraft:custom", {})
            walk_m = custom.get("minecraft:walk_one_cm", 0) / 100.0
            boat_m = custom.get("minecraft:boat_one_cm", 0) / 100.0
            horse_m = custom.get("minecraft:horse_one_cm", 0) / 100.0
            fish = custom.get("minecraft:fish_caught", 0)
            sleeps = custom.get("minecraft:sleep_in_bed", 0)
            deaths = custom.get("minecraft:deaths", 0)
            print(f"    Player: {label} ({uid})")
            print(
                f"      Walk={walk_m:.1f}m | Boat={boat_m:.1f}m | Horse={horse_m:.1f}m "
                f"| Fish={fish} | Sleeps={sleeps} | Deaths={deaths}"
            )
            adv_path = wprefix + f"advancements/{uid}.json"
            if adv_path in names:
                adv = json.loads(z.read(adv_path))
                milestones = []
                for k, v in adv.items():
                    if k.startswith("minecraft:recipes/") or k == "DataVersion":
                        continue
                    if isinstance(v, dict) and v.get("done"):
                        ts = next(iter(v.get("criteria", {}).values()), "")
                        milestones.append((ts, k.replace("minecraft:", "")))
                milestones.sort()
                if milestones:
                    print(f"      First milestone: {milestones[0][0]} -> {milestones[0][1]}")
                    print(f"      Last  milestone: {milestones[-1][0]} -> {milestones[-1][1]}")
                    print(f"      Completed non-recipe advancements: {len(milestones)}")
        print()

        # 3. Signs & signed written books decoded directly from Anvil region .mca
        print("[3] In-World Signs & Signed Books Decoded from Anvil .mca Chunks")
        sign_count = 0
        books = {}
        for mca in sorted(n for n in names if n.startswith(wprefix + "region/r.") and n.endswith(".mca")):
            for ch in parse_mca_chunks(z.read(mca)):
                for be in ch.get("block_entities", []):
                    bid = be.get("id", "")
                    pos = (be.get("x"), be.get("y"), be.get("z"))
                    if "sign" in bid:
                        sign_count += 1
                        lines = be.get("front_text", {}).get("messages", [])
                        print(f"    SIGN {pos} -> {' / '.join(map(str, lines))}")
                        # One sign can hold two different years of the story.
                        back = be.get("back_text", {}).get("messages", [])
                        if any(back):
                            print(f"    BACK {pos} -> {' / '.join(map(str, back))}")
                    for it in be.get("Items", []):
                        if it.get("id") in ("minecraft:apple", "minecraft:bowl"):
                            print(f"    ITEM {pos} -> {it['id']} x{it.get('count', 1)}")
                        if it.get("id") == "minecraft:written_book":
                            content = it.get("components", {}).get("minecraft:written_book_content", {})
                            title = content.get("title", {}).get("raw", "?")
                            author = content.get("author", "?")
                            pages = content.get("pages", [])
                            # Minecraft can omit the default generation on a signed original.
                            generation = content.get("generation", 0)
                            print(f"    BOOK {pos} [{bid}] -> 《{title}》 by {author} "
                                  f"({len(pages)} pages, generation={generation})")
                            if generation in (0, 1) and title == "等你来了就发车":
                                books[pos, generation] = (author, pages)
        if sign_count == 0:
            print("    (No signs found)")
        print(f"    Signs: {sign_count}")
        # Older releases predate the hill library. Only compare when both
        # editions are present, and compare the page contents, not just counts.
        original = books.get(((17, 63, 71), 0))
        copy = books.get(((-31, 112, -55), 1))
        if original and copy:
            if original != copy:
                raise ValueError("The library copy differs from the signed original.")
            print(f"    Library copy matches the original author and all {len(original[1])} pages.")
        print()

        # 4. Tamed horses, tamed cats & baby calves decoded from entity .mca
        print("[4] Notable Animals Decoded from Entity .mca Chunks")
        found_any = False
        for mca in sorted(n for n in names if n.startswith(wprefix + "entities/r.") and n.endswith(".mca")):
            for ch in parse_mca_chunks(z.read(mca)):
                for ent in ch.get("Entities", []):
                    eid = ent.get("id", "")
                    if eid == "minecraft:horse" and ent.get("Tame"):
                        found_any = True
                        huuid = int_array_to_uuid(ent["UUID"]) if "UUID" in ent else "?"
                        owner = int_array_to_uuid(ent["Owner"]) if "Owner" in ent else "?"
                        owner_name = known_uuids.get(owner, owner)
                        pos = [round(v, 2) for v in ent.get("Pos", [])]
                        equip = ent.get("equipment", {})
                        has_saddle = "saddle" in equip or ent.get("SaddleItem") is not None
                        print(
                            f"    HORSE UUID={huuid} | Variant={ent.get('Variant')} | Owner={owner_name} "
                            f"| Saddled={has_saddle} | Pos={pos}"
                        )
                    elif eid == "minecraft:cat" and "Owner" in ent:
                        found_any = True
                        cuuid = int_array_to_uuid(ent["UUID"]) if "UUID" in ent else "?"
                        owner = int_array_to_uuid(ent["Owner"])
                        owner_name = known_uuids.get(owner, owner)
                        pos = [round(v, 2) for v in ent.get("Pos", [])]
                        print(
                            f"    CAT   UUID={cuuid} | Variant={ent.get('variant')} | CollarColor={ent.get('CollarColor')} "
                            f"| Owner={owner_name} | Pos={pos}"
                        )
                    elif eid == "minecraft:cow":
                        muuid = int_array_to_uuid(ent["UUID"]) if "UUID" in ent else "?"
                        young = ent.get("Age", 0) < 0
                        if not young and muuid != MALT_UUID:
                            continue
                        found_any = True
                        label = "CALF" if young else "COW"
                        if muuid == MALT_UUID:
                            label += " (Malt)"
                        pos = [round(v, 2) for v in ent.get("Pos", [])]
                        print(f"    {label} UUID={muuid} | Age={ent.get('Age')} | Pos={pos}")
        if not found_any:
            print("    (No tamed horses/cats or calves found)")
    print("\n=== Save inspection complete ===")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scripts/verify_save.py <path-to-save.zip>")
        sys.exit(1)
    verify_archive(Path(sys.argv[1]))
