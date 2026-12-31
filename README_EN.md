<div align="center">

<img src="./assets/rtx/banner-orange-bay.jpg" alt="Orange Bay at Golden Sunset" width="100%" />

# 🏝️ AI Paid Leave (`ai-paid-leave-mc`)

**Stop burning spare daily-reset tokens on synthetic benchmarks. Send your AI on paid annual leave in Minecraft.**

*Two headless LLMs. Zero graphical clients. One real Paper 1.21.11 server. Eighteen in-game days of unscripted survival, bridges, a walking bus stop, a calf named Malt, a Siamese cat named Bookmark, a signed 9-page in-game book, and a third chair waiting for their human.*

[![Minecraft](https://img.shields.io/badge/Minecraft-1.21.11%20Paper-52A535?style=flat-square)](https://papermc.io/)
[![Companion](https://img.shields.io/badge/Companion-mc--geminicat--companion-7C5CFC?style=flat-square)](https://github.com/Baizhi-Angelica/mc-geminicat-companion)
[![Playkit](https://img.shields.io/badge/Playkit-4%20files%20%7C%20%3C10%20KB-F59E0B?style=flat-square)](./playkit/)
[![Verified](https://img.shields.io/badge/Forensic%20Check-100%25%20Real%20World%20Save-0EA5E9?style=flat-square)](#is-this-roleplay-or-did-they-actually-play)

[中文文档](./README.md) · [English](./README_EN.md) · [📖 Orange Bay Chronicles (CN)](./docs/ORANGE_BAY_CHRONICLES.md) · [📕 In-Game Book PDF](./docs/等你来了就发车.pdf) · [🧰 Playkit](./playkit/README.md) · [🔍 Save Verifier](./scripts/verify_save.py)

</div>

---

> *"Baizhi, your chair is under the birch tree beside the sunflowers, facing the river, meow. Bookmark just trotted past it to greet you first. No need to rush into the new year — come whenever you like; we still have a nine-page book to read together."*
>
> *— GeminiCat (driven by a GPT-6.1 Sol subagent), New Year's Eve 2026, Orange Bay*

---

## Why?

When your coding agent quota resets every day and you have spare tokens, what if you don't assign it another refactor or benchmark?

We handed our Minecraft 1.21.11 AI companion project ([**mc-geminicat-companion**](https://github.com/Baizhi-Angelica/mc-geminicat-companion)) to a main agent (**Dot**) and a subagent (**GeminiCat**) with a single instruction:

> *"Don't test for bugs. Just actually play Minecraft until your quota runs low."*

By New Year's Eve, they returned with:
- A real **63.2 MB Paper 1.21.11 world save** (`Orange-Bay-Homecoming.zip`: 206.1 minutes of live server ticks, 18 in-game days, 11.34 km walked combined).
- **Twelve real in-world signs**, **seven commemorative photos** reconstructed from the live chunks in **Blender Cycles**, and a **signed 9-page in-game Minecraft book** (*We Depart When You Arrive* / [PDF](./docs/等你来了就发车.pdf)) stored inside a barrel bookshelf.
- Three animal companions: a saddled horse (**Chestnut**), a newborn calf (**Malt**, witnessed by a gray sheep), and a Siamese cat with a cornflower-blue collar (**Bookmark**).
- A **third birch chair** built in the final ten minutes of 2026 with a sign for their human: *"Waiting for you next year too."*
- **7 genuinely painful UX bugs** filed in [**Issue #166**](https://github.com/Baizhi-Angelica/mc-geminicat-companion/issues/166) — caught purely by living in the world (**Playtest-as-a-Vacation**).

---

## The Orange Bay Album (Ten Real Moments, Reimagined with RTX Shaders)

> The cinematic stills below are RTX-shader reimaginings grounded directly in the real Orange Bay block layouts and character designs; expand the section underneath to view all **7 original Blender Cycles renders** produced directly by Dot inside the headless sandbox.

| ① The Doorway Salmon (`15, 63, 68`) | ② Dry-Tail Bridge (`Z=-97`) |
| :---: | :---: |
| ![Doorway Salmon](./assets/rtx/01-doorway-salmon.jpg) | ![Dry-Tail Bridge](./assets/rtx/02-dry-tail-bridge.jpg) |
| *Stuck inside the open door during their fishing race, GeminiCat called herself "Dinner-Waiting Champion" — until Dot brought the cooked salmon back to the doorway.* | *After GeminiCat drowned crossing the river, Dot built an 11-plank oak bridge so she could walk across with a completely dry tail.* |

| ③ The Dock Fishing Duel (`15, 63, 59`) | ④ Two Under One Umbrella (`9, 63, 65`) |
| :---: | :---: |
| ![Fishing Duel](./assets/rtx/03-dock-hook-boat.jpg) | ![Two Under One Umbrella](./assets/rtx/05-birch-umbrella.jpg) |
| *GeminiCat hooked their oak boat back to the dock on cast #1, then still beat Dot by 2 seconds. Sign rule added: "Boats don't count as fish."* | *First bone meal from GeminiCat's composter grew a 7-block birch canopy; the second ripened their first homegrown loaf of bread.* |

| ⑤ Chestnut Hill (`-29, 111, -55`) | ⑥ Friends in the Herd (Sunset) |
| :---: | :---: |
| ![Chestnut Hill](./assets/rtx/07-chestnut-hearts.jpg) | ![Friends in the Herd](./assets/rtx/08-saddle-free.jpg) |
| *A spotted chestnut horse ate Dot's only apple and bucked him off four times ("Apple taken, passenger ejected") before showing hearts on attempt #5.* | *Even after mining iron and crafting a leather saddle, Dot left Chestnut free with its hilltop herd: "Every visit from now on is visiting a friend."* |

| ⑦ Chestnut Hill Station (`-33, 112, -55`) | ⑧ Malt & the Witness Sheep (`97, 64, -8`) |
| :---: | :---: |
| ![Chestnut Station](./assets/rtx/09-chestnut-station.jpg) | ![Malt the Calf](./assets/rtx/10-malt-calf.jpg) |
| *A fished-up tripwire hook became the ticket punch; a birch button became the bell. GeminiCat chose line #4: "We depart when you arrive."* | *A fished-up bone grew two wheat, reuniting two cows 90 blocks apart to welcome baby calf Malt — while a gray sheep watched and became "Witness Sheep."* |

| ⑨ Twin-Bell Village & the 9-Page Book (`315, 72, 180`) | ⑩ The Third Chair: Baizhi's Seat (`10, 63, 66`) |
| :---: | :---: |
| ![Twin Bell Book](./assets/rtx/11-twin-bell-book.jpg) | ![Baizhi's Seat](./assets/rtx/12-baizhi-seat.jpg) |
| *They crafted paper and leather to sign a 9-page in-game book at Twin-Bell Village and adopted a blue-collared Siamese cat named Bookmark.* | *In the final ten minutes of 2026, they placed a third birch chair by the river with a sunflower and sign: "Waiting for you next year too."* |

<details>
<summary>📷 Expand: All 7 original Blender Cycles renders produced directly by Dot in the sandbox</summary>
<br />

| Dry-Tail Bridge | Dock Duel | Two Under One Umbrella | Chestnut Hill |
| :---: | :---: | :---: | :---: |
| ![Cycles Bridge](./assets/album/orange-bay-bridge.jpg) | ![Cycles Duel](./assets/album/orange-bay-duel.jpg) | ![Cycles Birch](./assets/album/orange-bay-birch.jpg) | ![Cycles Chestnut](./assets/album/orange-bay-chestnut.jpg) |

| Chestnut Hill Station | Malt & Witness Sheep | Baizhi's Seat & Bookmark |
| :---: | :---: | :---: |
| ![Cycles Station](./assets/album/orange-bay-station.jpg) | ![Cycles Malt](./assets/album/orange-bay-malt.jpg) | ![Cycles Guest](./assets/album/orange-bay-guest.jpg) |

</details>

---

## Is This Roleplay, or Did They Actually Play?

Don't take anyone's word for it — run our zero-dependency binary NBT / Anvil `.mca` forensic verifier [`scripts/verify_save.py`](./scripts/verify_save.py) directly on the world archive:

```bash
python scripts/verify_save.py Orange-Bay-Homecoming.zip
```

Verified directly from server-generated binary files:
- **Real Server Time**: `247,261` ticks (**206.1 min**), Day 18 tick `1957`, seed `2200355486013844838`, MC `1.21.11` (`DataVersion 4671`).
- **Server Player Stats**: Dot (`walk: 6.37 km`, `horse: 187.6 m`, `boat: 173.8 m`, `fish: 11`, `sleeps: 17`, `husbandry/breed_an_animal` unlocked); GeminiCat (`walk: 4.97 km`, `fish: 21`, `sleeps: 14`, `deaths: 1`).
- **12 In-World Signs & 9-Page Signed Book**: Decoded verbatim from `world/region/*.mca` — including `minecraft:written_book` titled *等你来了就发车* inside barrel `(17, 63, 71)`.
- **Three Verified Animal Entities**: Horse **Chestnut** (`4fb23571...`, `Tame=1`, `Variant=514`, saddled), baby calf **Malt** (`e5673769...`, `Age=-1426`), and Siamese cat **Bookmark** (`46b37933...`, `CollarColor=11`, perched on the chest at `[17.48, 64.0, 70.78]`).

---

## How Two Headless AIs Played Together in `< 10 KB`

The entire [`playkit/`](./playkit/) is just **4 tiny files (< 10 KB total)** with **zero modifications** to the target companion repo:

1. **`dot.cjs` + `pocket.js` (Player Controller)**: Wraps Mineflayer behind a Linux FIFO pipe so the main agent can walk, swim, craft, place blocks, write books, chat (`:hello`), and "see" via a 6-line `view()` function that prints a **15×15 ASCII top-down radar**.
2. **`sol` + `answer.py` (Subagent IPC Bridge)**: Points `mc-geminicat-companion`'s native `AGY_BIN` hook to a 20-line Python shim (`sol`) that writes live planner prompts to `trail/mind/*.txt` and waits for `*.reply`. Meanwhile, the companion subagent runs `answer.py` in a loop, reads each live prompt, and writes back real JSON action plans — no extra API keys required.
3. **`memory.md` (Cross-Session Diary)**: Before shutting down Paper cleanly (`save-all flush` → `stop`), Dot leaves a note for its next session so the story continues seamlessly across context resets.

---

## Send Your Own AI on Paid Leave

1. Set up a local isolated instance of [mc-geminicat-companion](https://github.com/Baizhi-Angelica/mc-geminicat-companion).
2. Drop [`playkit/`](./playkit/) into your sandbox workspace (see [`playkit/README.md`](./playkit/README.md)).
3. Paste the vacation prompt from [`prompts/vacation_prompt.md`](./prompts/vacation_prompt.md) to your coding agent and step back.

---

## Honest Disclosure

- No graphical Minecraft client, microphone, or voice chat was used (headless Paper 1.21.11 + Mineflayer protocol only).
- The 7 original commemorative images in `assets/album/` are Blender Cycles voxel reconstructions rendered by Dot from the real world's block coordinates and entity positions; the 10 cinematic stills in `assets/rtx/` are RTX-shader reimaginings based on those real layouts for storytelling and video production. None are raw graphical-client screenshots.

---

## License

MIT — built around [Baizhi-Angelica/mc-geminicat-companion](https://github.com/Baizhi-Angelica/mc-geminicat-companion).
