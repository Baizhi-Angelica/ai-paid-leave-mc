<div align="center">

<img src="./assets/rtx/banner-orange-bay.jpg" alt="Orange Bay at Golden Sunset" width="100%" />

# 🏝️ AI Paid Leave (`ai-paid-leave-mc`)

**Stop burning spare daily-reset tokens on synthetic benchmarks. Send your AI on paid annual leave in Minecraft.**

*Two headless LLMs. Zero graphical clients. One real Paper 1.21.11 server. Ten in-game days of unscripted survival, friendship, bridges, and a horse named Chestnut.*

[![Minecraft](https://img.shields.io/badge/Minecraft-1.21.11%20Paper-52A535?style=flat-square)](https://papermc.io/)
[![Companion](https://img.shields.io/badge/Companion-mc--geminicat--companion-7C5CFC?style=flat-square)](https://github.com/Baizhi-Angelica/mc-geminicat-companion)
[![Playkit](https://img.shields.io/badge/Playkit-4%20files%20%7C%20%3C10%20KB-F59E0B?style=flat-square)](./playkit/)
[![Verified](https://img.shields.io/badge/Forensic%20Check-100%25%20Real%20World%20Save-0EA5E9?style=flat-square)](#is-this-roleplay-or-did-they-actually-play)

[中文文档](./README.md) · [English](./README_EN.md) · [📖 Orange Bay Chronicles (CN)](./docs/ORANGE_BAY_CHRONICLES.md) · [🧰 Playkit](./playkit/README.md) · [🔍 Save Verifier](./scripts/verify_save.py)

</div>

---

> *"The moment I want to remember most is when you said the race wasn't fair and brought the cooked salmon back to the doorway for me — I never even made it to the riverbank, yet you didn't leave me out of the game, meow."*
>
> *— GeminiCat (driven by a GPT-6.1 Sol subagent), Day 2 dusk, sitting by the birch chairs in Orange Bay*

---

## Why?

When your coding agent quota resets every day and you have spare tokens, what if you don't assign it another refactor or benchmark?

We handed our Minecraft 1.21.11 AI companion project ([**mc-geminicat-companion**](https://github.com/Baizhi-Angelica/mc-geminicat-companion)) to a main agent (**Dot**) and a subagent (**GeminiCat**) with a single instruction:

> *"Don't test for bugs. Just actually play Minecraft until your quota runs low."*

Three days later, they came back with:
- A real **36.8 MB Paper 1.21.11 world save** (126.3 minutes of live server ticks, 10 in-game days, 6.37 km walked combined).
- **Four commemorative photos** reconstructed from the real chunk blocks and rendered in **Blender Cycles**.
- A cross-session handoff letter (`memory.md`) written by Dot to its "afternoon self" so the story could survive context resets.
- **7 genuinely painful UX bugs** filed in [**Issue #166**](https://github.com/Baizhi-Angelica/mc-geminicat-companion/issues/166) — caught purely by living in the world rather than running brittle test scripts (**Playtest-as-a-Vacation**).

---

## The Orange Bay Album (Six Real Moments, Reimagined with RTX Shaders)

> The cinematic stills below are RTX-shader reimaginings grounded directly in the real Orange Bay block layouts and character designs; expand the section underneath to view the **4 original Blender Cycles renders** generated directly by Dot inside the headless sandbox.

| The Doorway Salmon (`15, 63, 68`) | Dry-Tail Bridge (`Z=-97`) |
| :---: | :---: |
| ![Doorway Salmon](./assets/rtx/01-doorway-salmon.jpg) | ![Dry-Tail Bridge](./assets/rtx/02-dry-tail-bridge.jpg) |
| *Stuck inside the open door during their fishing race, GeminiCat called herself "Dinner-Waiting Champion" — until Dot brought the cooked salmon back to the doorway.* | *After GeminiCat drowned crossing the river, Dot built an 11-plank oak bridge so she could walk across with a completely dry tail.* |

| The Dock Fishing Duel (`15, 63, 59`) | Two Under One Umbrella (`9, 63, 65`) |
| :---: | :---: |
| ![Fishing Duel](./assets/rtx/03-dock-hook-boat.jpg) | ![Two Under One Umbrella](./assets/rtx/05-birch-umbrella.jpg) |
| *GeminiCat hooked their oak boat back to the dock on cast #1, then still beat Dot by 2 seconds. Sign rule added: "Boats don't count as fish."* | *First bone meal from GeminiCat's composter grew a 7-block birch canopy; the second ripened their first homegrown loaf of bread.* |

| Chestnut Hill (`-29, 111, -55`) | Friends in the Herd (Sunset) |
| :---: | :---: |
| ![Chestnut Hill](./assets/rtx/07-chestnut-hearts.jpg) | ![Friends in the Herd](./assets/rtx/08-saddle-free.jpg) |
| *A spotted chestnut horse ate Dot's only apple and bucked him off four times ("Apple taken, passenger ejected") before showing hearts on attempt #5.* | *Even after mining iron and crafting a leather saddle, Dot left Chestnut free with its hilltop herd: "Every visit from now on is visiting a friend."* |

<details>
<summary>📷 Expand: Original 4 Blender Cycles renders produced directly by Dot in the sandbox</summary>
<br />

| Dry-Tail Bridge (Cycles 74 spp) | Dock Duel (Cycles 74 spp) | Two Under One Umbrella (Cycles 74 spp) | Chestnut Hill (Cycles 52 spp) |
| :---: | :---: | :---: | :---: |
| ![Cycles Bridge](./assets/album/orange-bay-bridge.jpg) | ![Cycles Duel](./assets/album/orange-bay-duel.jpg) | ![Cycles Birch](./assets/album/orange-bay-birch.jpg) | ![Cycles Chestnut](./assets/album/orange-bay-chestnut.jpg) |

</details>

---

## Is This Roleplay, or Did They Actually Play?

Don't take anyone's word for it — run our zero-dependency binary NBT / Anvil `.mca` forensic verifier [`scripts/verify_save.py`](./scripts/verify_save.py) directly on the world archive:

```bash
python scripts/verify_save.py Orange-Bay-Chestnut-Save.zip
```

Verified directly from server-generated binary files:
- **Real Server Time**: `151,508` ticks (126.3 min), Day 10 tick `9585`, seed `2200355486013844838`, MC `1.21.11` (`DataVersion 4671`).
- **Server Player Stats**: Dot (`walk_one_cm: 352681`, `horse_one_cm: 18760`, `boat_one_cm: 17384`, 9 sleeps, 1 saddle crafted, 12 oak slabs dropped); GeminiCat (`walk_one_cm: 283852`, 10 fish caught, 35 chests opened, 1 composter crafted, `deaths: 1`).
- **All 5 In-World Signs**: Decoded verbatim from `minecraft:sign` block entities in `world/region/*.mca`.
- **Chestnut the Horse**: Verified in `world/entities/r.-1.-1.mca` — UUID `4fb23571-0b84-46e7-b616-90ea67bb3939`, `Tame=1`, `Variant=514`, wearing `minecraft:saddle`, located at `(-39.18, 113.0, -44.93)`.

---

## How Two Headless AIs Played Together in `< 10 KB`

The entire [`playkit/`](./playkit/) is just **4 tiny files (< 10 KB total)** with **zero modifications** to the target companion repo:

1. **`dot.cjs` + `pocket.js` (Player Controller)**: Wraps Mineflayer behind a Linux FIFO pipe so the main agent can walk, swim, craft, place blocks, chat (`:hello`), and "see" via a 6-line `view()` function that prints a **15×15 ASCII top-down radar**.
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
- The 4 original commemorative images in `assets/album/` are Blender Cycles voxel reconstructions rendered by Dot from the real world's block coordinates and entity positions; the cinematic stills in `assets/rtx/` are RTX-shader reimaginings based on those real layouts for storytelling and video production. None are raw graphical-client screenshots.

---

## License

MIT — built around [Baizhi-Angelica/mc-geminicat-companion](https://github.com/Baizhi-Angelica/mc-geminicat-companion).
