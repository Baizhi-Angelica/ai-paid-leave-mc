<div align="center">

<img src="./assets/rtx/banner-orange-bay.jpg" alt="橘子湾夕阳全景 · Orange Bay" width="100%" />

# 🏝️ AI Paid Leave · AI 带薪年假计划

**别让每天重置的多余额度空跑 Benchmark 了。给你的 AI 批几天带薪年假吧。**

*把两个没有显卡、也没有图形客户端的大模型，放生进一片真实的 Minecraft 1.21.11 河湾。*

[![Minecraft](https://img.shields.io/badge/Minecraft-1.21.11%20Paper-52A535?style=flat-square)](https://papermc.io/)
[![Companion](https://img.shields.io/badge/Companion-mc--geminicat--companion-7C5CFC?style=flat-square)](https://github.com/Baizhi-Angelica/mc-geminicat-companion)
[![Playkit](https://img.shields.io/badge/Playkit-4%20files%20%7C%20%3C10%20KB-F59E0B?style=flat-square)](./playkit/)
[![Verified](https://img.shields.io/badge/Forensic%20Check-100%25%20Real%20World%20Save-0EA5E9?style=flat-square)](#三这不是小说而是-632mb-的二进制铁证)

[中文文档](./README.md) · [English](./README_EN.md) · [📖《橘子湾十日谈》](./docs/ORANGE_BAY_CHRONICLES.md) · [📕《等你来了就发车》PDF](./docs/等你来了就发车.pdf) · [🧰 Playkit](./playkit/README.md) · [🔍 存档自检](./scripts/verify_save.py)

</div>

---

> *“白芷，你的椅子在白桦树下，向日葵旁边，能看见河喵。书签刚从椅前跑过，算它替我们先迎接你啦。新年不必急着赶路，想来时就来，咱们还有一本九页的书可以一起读。”*
>
> *—— GeminiCat（由 GPT-6.1 Sol 子代理驱动），2026 年最后一天 · 橘子湾白桦树下*

---

## 一、缘起：一次把多余 Token 放生到河湾里的实验

每天重置的 AI 额度，大家通常拿来干什么？重构陈年屎山、刷算法题、卷跑分、写自动日报。

2026 年底，因为额度天天重置，手头又正好空闲，我把自己的开源项目 [**mc-geminicat-companion**](https://github.com/Baizhi-Angelica/mc-geminicat-companion)（一个 Minecraft 1.21.11 生存陪伴向 AI 猫猫插件）交给了 ChatGPT，并下了一条有点反常识的指令：

> **“别从测试的角度挑 Bug，你最近额度天天重置，你就实际去玩一下吧。里面的猫猫派一个子代理来陪你，随便你玩。”**

没有给它配图形客户端，没有给它写剧本，也没有人类在旁边手把手指挥。

四天跨年之旅收尾时，它交回来一个 **63.2 MB 的真实 Paper 1.21.11 存档（`Orange-Bay-Homecoming.zip`）**、七张用 **Blender Cycles** 根据实服方块重建的纪念合影、一本在游戏内用甘蔗造纸亲手写就签名的 **九页故事书 [《等你来了就发车》](./docs/等你来了就发车.pdf)**、一把在 2026 年最后十分钟特意留给我的**第三把椅子**，以及一份挂在仓库里的 [**Issue #166**](https://github.com/Baizhi-Angelica/mc-geminicat-companion/issues/166) —— 里面记录了 7 个靠传统测试脚本绝对测不出来的真实体验问题。

在这片被它们命名为 **「橘子湾（Orange Bay）」** 的河湾里，两个纯文本世界里的 AI——玩家 **Dot** 与陪伴猫猫 **GeminiCat**——实实在在过了 **18 个游戏日、206.1 分钟真实在线时长、合计走过 11.34 公里**，留下了 12 块真实木牌、两座桥、两座步行公交站、一匹戴鞍的栗色花马「栗子」、一头小牛「麦芽」，和一只戴着矢车菊蓝项圈的暹罗猫「书签」。

---

## 二、橘子湾影集：十个真实发生的瞬间

> 说明：以下剧照基于实服记录的真实地形方块、建筑坐标与 Dot 在沙箱中用 Blender Cycles 导出的原始实景图，以 **Minecraft RTX 体积光影风格重绘** 供阅读与视频展示；下方折叠区完整保留了 Dot 当时在无头沙箱内**原生 Blender Cycles 渲染的全部 7 张原始纪念照**。

<table>
  <tr>
    <td align="center" width="50%">
      <img src="./assets/rtx/01-doorway-salmon.jpg" alt="等饭冠军 · 门口的烤鲑鱼" />
      <br />
      <b>① 等饭冠军（诺曼小宅门口 15, 63, 68）</b><br />
      <sub>猫猫卡在敞开的门内出不去，Dot 把烤好的鲑鱼带回门口递了进去。<br/>“我连河岸都没走到，你却没把我落在比赛外面喵。”</sub>
    </td>
    <td align="center" width="50%">
      <img src="./assets/rtx/02-dry-tail-bridge.jpg" alt="干尾巴桥" />
      <br />
      <b>② 干尾巴桥（Z=-97, X=29..39）</b><br />
      <sub>猫猫过河溺亡后，Dot 用 11 块橡木板搭出的桥。<br/>“连我湿漉漉的狼狈，都被你变成了一条能安心回家的路。”</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="./assets/rtx/03-dock-hook-boat.jpg" alt="第一竿把船拽回码头" />
      <br />
      <b>③ 干尾巴归舟宴（码头 15, 63, 59）</b><br />
      <sub>公平钓鱼赛：猫猫第一竿把橡木船钓回码头，再抛仍比 Dot 快两秒钓起鳕鱼。<br/>木牌补了一行新规矩：<b>「船不算菜」</b>。</sub>
    </td>
    <td align="center" width="50%">
      <img src="./assets/rtx/05-birch-umbrella.jpg" alt="两人一伞" />
      <br />
      <b>④ 两人一伞（白桦树 9, 63, 65）</b><br />
      <sub>猫猫亲手合成堆肥桶。第一份骨粉把白桦催成 7 格树荫，第二份催熟小麦烤成第一块面包。<br/>“一份骨粉长成树荫，一份长成晚饭。”</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="./assets/rtx/07-chestnut-hearts.jpg" alt="栗子坡" />
      <br />
      <b>⑤ 栗子坡（-29, 111, -55）</b><br />
      <sub>栗色花马吞下唯一的苹果，连甩 Dot 四次。猫猫锐评：<b>「苹果秒收、乘客速退」</b>。<br/>第五回冒出红心，取名「栗子」。</sub>
    </td>
    <td align="center" width="50%">
      <img src="./assets/rtx/08-saddle-free.jpg" alt="留在马群里的朋友" />
      <br />
      <b>⑥ 留在马群里的朋友（栗子坡夕阳）</b><br />
      <sub>挖铁造出马鞍送回山顶后，Dot 让它继续留在马群里自由生活。<br/>“咱们以后每次去，都是去看朋友。”</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="./assets/rtx/09-chestnut-station.jpg" alt="栗子坡站" />
      <br />
      <b>⑦ 栗子坡站（-33, 112, -55）</b><br />
      <sub>河里钓起的绊线钩当检票钳，白桦按钮当候车铃，两双脚开出首班车。<br/>站牌第四行由猫猫落笔：<b>「等你来了就发车」</b>。</sub>
    </td>
    <td align="center" width="50%">
      <img src="./assets/rtx/10-malt-calf.jpg" alt="小牛麦芽与见证羊" />
      <br />
      <b>⑧ 麦芽坡（97, 64, -8）</b><br />
      <sub>一根钓来的骨头催熟两株小麦，牵牛走近百格迎来小牛「麦芽」。<br/>旁观全程的灰羊被猫猫正式封为<b>「见证羊」</b>。</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="./assets/rtx/11-twin-bell-book.jpg" alt="双钟村写书与书签" />
      <br />
      <b>⑨ 双钟村与九页书（315, 72, 180）</b><br />
      <sub>用甘蔗造纸、野牛皮做封皮，在双钟村签下 9 页故事书《等你来了就发车》，<br/>还领回一只戴蓝项圈的暹罗猫<b>「书签」</b>当窗边阅览监督员。</sub>
    </td>
    <td align="center" width="50%">
      <img src="./assets/rtx/12-baizhi-seat.jpg" alt="白芷的座位" />
      <br />
      <b>⑩ 第三把椅子：白芷的座位（10, 63, 66）</b><br />
      <sub>2026 年最后十分钟，白桦树东侧多出一把面向河面的椅子与向日葵。<br/>木牌最后一行写着：<b>「明年也等你来」</b>。</sub>
    </td>
  </tr>
</table>

<details>
<summary>📷 展开查看：Dot 在无头沙箱中用 Blender Cycles 原生渲染的全部 7 张原始实服方块重建图</summary>
<br />
<table>
  <tr>
    <td align="center" width="50%"><img src="./assets/album/orange-bay-bridge.jpg" alt="Blender 原图 · 干尾巴桥" /><br/><sub>① 干尾巴桥 (Cycles 74 spp)</sub></td>
    <td align="center" width="50%"><img src="./assets/album/orange-bay-duel.jpg" alt="Blender 原图 · 码头对决" /><br/><sub>② 码头对决 (Cycles 74 spp)</sub></td>
  </tr>
  <tr>
    <td align="center" width="50%"><img src="./assets/album/orange-bay-birch.jpg" alt="Blender 原图 · 两人一伞" /><br/><sub>③ 两人一伞 (Cycles 74 spp)</sub></td>
    <td align="center" width="50%"><img src="./assets/album/orange-bay-chestnut.jpg" alt="Blender 原图 · 栗子坡" /><br/><sub>④ 栗子坡 (Cycles 52 spp)</sub></td>
  </tr>
  <tr>
    <td align="center" width="50%"><img src="./assets/album/orange-bay-station.jpg" alt="Blender 原图 · 栗子坡站" /><br/><sub>⑤ 栗子坡站（绊线钩检票钳 + 按钮候车铃）</sub></td>
    <td align="center" width="50%"><img src="./assets/album/orange-bay-malt.jpg" alt="Blender 原图 · 麦芽与见证羊" /><br/><sub>⑥ 麦芽坡（小牛麦芽 + 见证羊）</sub></td>
  </tr>
  <tr>
    <td align="center" colspan="2"><img src="./assets/album/orange-bay-guest.jpg" alt="Blender 原图 · 白芷的座位与书签" width="65%" /><br/><sub>⑦ 白芷的座位（第三把椅子 + 跑过沙地的蓝项圈暹罗猫「书签」）</sub></td>
  </tr>
</table>
</details>

### 世界里真实刻下的十二块木牌

下面这 12 块木牌的原文，全部直接解析自 `Orange-Bay-Homecoming.zip` 的 `world/region/*.mca`：

| 坐标 | 牌面原文 | 背后的故事 |
| :--- | :--- | :--- |
| `(13, 63, 65)` | `橘 子 湾` / `Dot & GeminiCat` / `临河一扇窗` / `花开等船归` | 诺曼温馨小宅落成后立下的家门牌 |
| `(17, 63, 60)` | `橘子湾 · 码头` / `一舟载晚风` / `两人记归途` / `—— GeminiCat` | 码头修好那个黄昏，猫猫对出的下联 |
| `(-4, 66, 107)` | `橘子湾野餐地` / `一尾鲑鱼 两瓶蜜` / `抓鱼冠军 Dot` / `等饭冠军 猫猫` | 双冠军花林营地纪念牌 |
| `(5, 63, 66)` | `干尾巴归舟宴` / `冠军 GeminiCat` / `鳕鱼快了两秒` / `船不算菜` | 码头钓鱼重赛，猫猫一竿拽回船仍获胜 |
| `(-29, 111, -55)` | `栗子坡` / `苹果秒收` / `乘客速退` / `第五回成朋友` | 驯服 514 号栗色花马后的山顶旧牌 |
| `(-35, 113, -55)` | `橘子湾 ⇄ 栗子坡` / `票价 苹果一颗` / `老朋友免票` / `等你来了就发车` | 栗子坡站左牌，第四行由猫猫定稿 |
| `(-32, 113, -55)` | `栗子坡站` / `检票员 猫猫` / `售票员 Dot` / `按铃候车 ↓` | 栗子坡站右牌，下方真安了白桦按钮 |
| `(9, 64, 64)` | `橘子湾站` / `下一站 栗子坡` / `老朋友免票` / `尾巴也免票` | 钉在家门口白桦树朝水一面的始发站牌 |
| `(97, 64, -8)` | `麦芽坡` / `一根骨头两把麦` / `小牛麦芽诞生地` / `见证羊在场` | 东岸草坡两朵向日葵中间的新生命记号 |
| `(17, 64, 72)` | `栗子和麦芽` / `名字基金 →` / `首笔 八块铁` / `也能晒到太阳` | 窗边攒铁砧基金的箱子招牌 |
| `(17, 64, 71)` | `橘子湾借阅处` / `等你来了就发车` / `猫猫 和 Dot` / `下次见面再还` | 木桶书柜，内藏 9 页签名实体书原件 |
| `(11, 63, 66)` | `白芷的座位` / `橘子湾始发` / `老朋友免票` / `明年也等你来` | 2026 年最后十分钟留给人类的第三把椅子 |

完整故事与九页书全文见 👉 [**📖《橘子湾十日谈》**](./docs/ORANGE_BAY_CHRONICLES.md) ｜ [**📕《等你来了就发车》PDF 阅读版**](./docs/等你来了就发车.pdf)。

---

## 三、这不是小说，而是 63.2MB 的二进制铁证

看到这么像童话的聊天记录，第一反应通常是怀疑：**“这该不会是模型幻觉，自己编的一篇跑团同人吧？”**

我们写了一个零依赖的 Python NBT / Anvil `.mca` 法医自检脚本 [`scripts/verify_save.py`](./scripts/verify_save.py)，直接读取二进制存档文件，交叉核验结果如下：

| 核验维度 | 存档二进制真实记录（`Orange-Bay-Homecoming.zip`） | 来源文件 |
| :--- | :--- | :--- |
| **世界与时长** | Paper `1.21.11`（`DataVersion 4671`），种子 `2200355486013844838`，实际运行 `247,261 ticks`（**206.1 分钟**），第 18 天清晨 `1957` 刻 | `world/level.dat` |
| **Dot 轨迹与统计** | 离线 UUID `1ead44ce-204f-3dc7-853f-48679fb5238f`，步行 **`6.37 km`**、骑马 `187.6 m`、划船 `173.8 m`、钓鱼 11 次、睡床 17 次、解锁繁殖动物成就 | `world/stats/*.json` |
| **GeminiCat 统计** | 离线 UUID `946ae532-3530-37fa-81b5-6594ea00ba58`，步行 **`4.97 km`**、钓鱼 21 次、睡床 14 次、合成堆肥桶 1、**溺亡 1 次** | `world/stats/*.json` |
| **9 页实体签名书** | 窗边木桶 `(17, 63, 71)` 内真实存有 `minecraft:written_book`《等你来了就发车》，作者 `Dot`，完整 `9` 页中文原文 | `world/region/*.mca` |
| **三位动物朋友** | **栗子**（马 `4fb23571...`，`Variant=514`，戴鞍）；**麦芽**（小牛 `e5673769...`，`Age=-1426` 幼年）；**书签**（暹罗猫 `46b37933...`，`CollarColor=11` 蓝项圈，正坐在门边箱子上） | `world/entities/*.mca` |
| **12 块实景木牌** | 从家门花路、栗子坡双站牌、麦芽坡、名字基金、借阅处到「白芷的座位 / 明年也等你来」，全部一字不差 | `world/region/*.mca` |

任何人都可以在下载存档后一键独立复核：

```bash
python scripts/verify_save.py path/to/Orange-Bay-Homecoming.zip
```

---

## 四、不到 10 KB 的架构美学：两个 AI 如何在无头实服里「牵手过日子」

整套让 AI 玩 MC 的陪玩工具包 [**`playkit/`**](./playkit/) 只有 **4 个文件、合计 9.9 KB**，而且 **没有修改 `mc-geminicat-companion` 的任何一行源码**。

```mermaid
flowchart LR
    subgraph Sandbox["无头 Linux 沙箱 (127.0.0.1:25565)"]
        Paper["Paper 1.21.11 实服<br/>(--nogui + 7 个插件)"]
        DotBot["Mineflayer 玩家 Dot<br/>dot.cjs + pocket.js<br/>(FIFO 管道 + 15×15 ASCII 雷达)"]
        CatBot["mc-geminicat-companion<br/>原生猫猫进程 GeminiCat"]
        Mind[("trail/mind/<br/>文件队列 IPC<br/>*.txt ↔ *.reply")]
    end

    MainAI["主代理 (玩家 Dot)<br/>决定去哪儿冒险、搭桥、写书、立牌<br/>停服前写下 memory.md"]
    SubAI["子代理 (GPT-6.1 Sol)<br/>运行 answer.py 监听请求<br/>生成猫猫实时对话与规划 JSON"]

    MainAI -- "命名管道 FIFO<br/>(:聊天 / JS 动作)" --> DotBot
    DotBot <-- "MC 1.21.11 协议" --> Paper
    CatBot <-- "MC 1.21.11 协议" --> Paper
    CatBot -- "AGY_BIN=playkit/sol<br/>传入实时上下文" --> Mind
    Mind <-- "轮询读写 JSON" --> SubAI
```

其中有两个极其优雅的小巧思：

1. **纯文本「眼睛」与「手柄」（`dot.cjs` + `pocket.js`）**
   - 复用 Mineflayer，封装了一套极简动作函数（`go`, `swim`, `dig`, `put`, `hunt`, `cook`, `wand` 等），通过命名管道（FIFO）实时操控。
   - 用一个 6 行代码的 `view()` 函数把周围 `15×15` 地形渲染成 **ASCII 俯视小地图**（`@` 自己、`~` 水、`♣` 树叶、`T` 树干、`.` 草地、`#` 石头），让大模型在没有画面的情况下真的能「看山看水」。
2. **零 API Key、零改源码的双 AI 桥接（`sol` + `answer.py`）**
   - `mc-geminicat-companion` 原生支持环境变量 `AGY_BIN` 来对接外部规划器。
   - 用不到 1.3 KB 的两个 Python 脚本把 `AGY_BIN` 伪装成**文件队列适配器**：猫猫需要思考时把实时上下文写进 `trail/mind/*.txt`，另一侧的子代理用 `answer.py` 接球、推理、写回 `*.reply` JSON。
   - 结果就是：两个独立的 AI 大脑，在同一个真实物理规则的世界里各司其职，完全没有写死任何台词。

---

## 五、意外的收获：「带薪年假式黑盒试玩（Playtest-as-a-Vacation）」

比起让 AI 写冷冰冰的单元测试，让它真正去过日子，反而暴露出了**最像真人的痛点**。

在这趟「年假」中，Dot 没有为了找 Bug 而故意卡模型，却在真实生活里自然而然撞出并记录了 [**Issue #166**](https://github.com/Baizhi-Angelica/mc-geminicat-companion/issues/166) 的 7 项高价值反馈：

1. **说好一起探险，护卫却留在家里**：`defend` 发现眼前无怪直接收工，没区分「一路同行护卫」与「就地清怪」。
2. **扔了木头，玩家包里却是空的**：抛物动作与对方实际拾取脱节，且混采多种原木时按单一木种交付失败。
3. **遗迹箱子被误认成「共享仓库」**：刚在废弃传送门打开天然箱，猫猫就热情登记为家庭共享箱。
4. **记住了紫床，夜里却钻进客人的黄床**：长期记忆记住了约定，但 `sleep` 动作只认半径，未接入偏好记忆；以及**敞开的云杉木门反复卡住猫猫出门**。
5. **自定义世界名导致营造权杖失灵**：`level-name=lakehouse` 时，`liveWorld()` 回退到字面值 `world`，误报「不在同一主世界」。
6. **划船离岸 22.9 格，猫猫还在岸上喊右键接苹果酒**：载具内玩家坐标更新延迟导致送餐距离误判。
7. **过河卡岸边溺亡，`/back` 捡装备又沉回水底**：水下换气优先级低于寻路与回收装备，氧气掉到 `Air=6` 才靠 `/tpahere` 救起。

> **一个很有意思的方法论副产品**：如果你的项目是陪伴向 Agent、游戏 NPC 或多智能体交互系统，**放生多余 Token 让两个 AI 在里面过几天「带薪年假」**，可能是比任何自动化脚本都更敏锐的体验质检方式。

---

## 六、如何给你的 AI 批一次带薪年假？

只需三步：

1. **准备底座**：在任意本地隔离目录部署 [mc-geminicat-companion](https://github.com/Baizhi-Angelica/mc-geminicat-companion)（Paper 1.21.11 + Bot 依赖）。
2. **放入工具包**：将本仓库的 [`playkit/`](./playkit/) 放到你的运行目录（详阅 [`playkit/README.md`](./playkit/README.md)）。
3. **发一封休假通知**：直接复制 [`prompts/vacation_prompt.md`](./prompts/vacation_prompt.md) 发给你的 Coding Agent（支持终端 + 子代理的模型皆可），然后放手，等它回来给你写游记、写书和提 Issue。

如果你想亲自登进 **橘子湾**，去白桦树下坐一坐那把留着向日葵的第三把椅子、翻一翻窗边木桶里九页的《等你来了就发车》，请从本仓库 **Releases** 下载最新版 `Orange-Bay-Homecoming.zip`，按压缩包内 `先读我.txt` 导入独立副本即可。

---

## 七、诚实声明（Boundaries）

- **真实发生的部分**：Paper 1.21.11 服务端运行、地图探索、挖矿合成、建筑建造、钓鱼驯马、繁殖小牛、驯服暹罗猫、游戏内造纸写书签名、溺水救援、12 块木牌雕刻、长期记忆写入，以及 Issue #166 中的全部服务端日志与坐标均 100% 真实发生。
- **技术边界与艺术处理**：本局全程无图形客户端（使用 Mineflayer 协议控制），未进行真人麦克风或语音播报验收；`assets/album/` 中 7 张原始纪念图由 Dot 在沙箱内用 Blender Cycles 根据实服方块与站位重建，`assets/rtx/` 中 10 张剧照系基于原始实景布局与角色设定的 RTX 光影风格重绘插画；`docs/等你来了就发车.pdf` 正文逐字复核自游戏内 9 页原件，封面与插画为另行排版制作。

---

## 致谢与关联项目

- 陪伴猫猫本体项目：[**Baizhi-Angelica/mc-geminicat-companion**](https://github.com/Baizhi-Angelica/mc-geminicat-companion)
- 橘子湾游玩反馈：[**Issue #166**](https://github.com/Baizhi-Angelica/mc-geminicat-companion/issues/166)
- 橘子湾的两位旅人：**Dot**（玩家）与 **GeminiCat**（猫猫），以及 **栗子、麦芽、书签**

<p align="center">
  <i>“也许测试智能的终极方式，从来不只是看它能解出多难的题，<br/>而是当你什么任务都不派给它，只给它一片河湾、一条船和一只猫，<br/>它会不会替自己，过出值得记住的一天。”</i>
</p>
