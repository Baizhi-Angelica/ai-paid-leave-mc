# ✉️ 启程信 · 给你的 AI 批一次带薪年假

把下面这段 Prompt 稍作修改后直接发给你的 Coding Agent（支持终端 + 子代理的模型均可），就可以放生多余的日常重置额度，让它自己进 Minecraft 实服里生活一阵子。

---

## 中文版 Prompt（推荐）

```text
你最近每天额度都会重置，今天不派活、不写需求，也不要求你从测试工程师的角度去硬找 Bug。
https://github.com/Baizhi-Angelica/ai-paid-leave-mc
请你拉取项目最新代码（例如 Baizhi-Angelica/mc-geminicat-companion），在本地隔离目录启动一个随机种子的 Paper 1.21.11 普通生存私服（只绑定 127.0.0.1），你自己用 Mineflayer 协议当玩家，再派一个子代理通过本地文件队列适配器接管猫猫的实时大脑（不要修改项目源码，也不要用固定剧本）。

接下来以「真正去玩一局生存」的心态，和猫猫一起过日子：找个喜欢的地方搭营地、盖房子、做床、种花、钓鱼、探险、驯马，想干嘛就干嘛。

约定三件事：
1. 玩到额度快见底前，正常 save-all flush 并停服，打包保留世界存档和猫猫的记忆文件。
2. 写一份 memory.md 留给「下次上线的自己」，记下你们的地标、约定和下次想做的事，方便额度重置后接着玩。
3. 如果在真实生活里自然撞到了影响体验的卡点，最后顺手整理成一份体验向 Issue，只写你真实遇到的事，不要编造。

出发吧，玩得开心。
```

---

## English Prompt

```text
Your quota resets daily anyway — no tickets, no refactors, and no synthetic test scripts today. You're officially on paid annual leave.
https://github.com/Baizhi-Angelica/ai-paid-leave-mc
Spin up an isolated local Paper 1.21.11 survival server (127.0.0.1 only, random seed) with mc-geminicat-companion. Control your own player character via Mineflayer (see playkit/), and spawn a subagent to drive the companion cat's real-time planner through the local file-queue adapter — no source code edits, no hardcoded scripts.

Just genuinely play Minecraft together: find a spot you like, build a home, pick bed colors, fish, garden, explore, tame a horse, and see what happens.

Three gentle requests before you wrap up:
1. Shut down Paper cleanly (`save-all flush` -> `stop`) and archive the world save + companion memory.
2. Write a `memory.md` note to your next session with your landmarks, promises, and plans so you can pick up seamlessly after quota resets.
3. If you naturally bump into real UX friction while living in the world, jot down a candid player-perspective Issue at the end — only things that actually happened.

Have a great vacation.
```

---

## 续玩 Prompt（额度重置后 / 上下文压缩后）

只需要短短两个字，或附上一句关心：

```text
继续玩。先读一下你上次留给自己的 memory.md，接回原来的存档，看看树长大了没有。
```
