# 🧰 Orange Bay Playkit（< 10 KB 双 AI 实服陪玩工具包）

这四个文件是橘子湾十日生存的真实幕后骨架——**不装图形客户端、不改 `mc-geminicat-companion` 任何一行源码、不需要额外 API 密钥**，让主代理与子代理直接在本地 Paper 1.21.11 服务端里实时联机。

---

## 文件一览

| 文件 | 大小 | 职责 |
| :--- | :--- | :--- |
| [`dot.cjs`](./dot.cjs) | ~5.4 KB | Mineflayer 玩家客户端：封装寻路、挖掘、合成、放置、战斗与 `15×15` ASCII 俯视雷达 `view()`，通过标准输入（FIFO）逐行接收指令或 `:聊天`。 |
| [`pocket.js`](./pocket.js) | ~3.4 KB | 生存快捷动作扩展：游泳、开箱/存取、熔炉烤肉、营造权杖交互、动物/危险扫描，以及睡床与拾取事件日志。 |
| [`sol`](./sol) | ~0.6 KB | 伪装成外部规划器的 `AGY_BIN` 可执行适配器：将猫猫的实时上下文写入 `mind/<ns>.txt` 并轮询等待 `.reply`。 |
| [`answer.py`](./answer.py) | ~0.8 KB | 子代理侧监听器：持续读取 `mind/*.txt` 中的 `REQ`，将子代理生成的规划 JSON 写回 `.reply`，直到收到 `done` 标记。 |

---

## 工作原理

1. **主代理（玩家 Dot）** 在后台拉起 Paper 1.21.11（`--nogui`），创建两条 Linux 命名管道（`$run/console` 和 `$run/player`），然后启动 `dot.cjs` 和原生 `mc-geminicat-companion` 进程。
2. 启动猫猫进程时，将环境变量 `PLANNER_BACKEND=agy`、`AGY_BIN=$PWD/trail/sol` 指向本目录的 `sol`。
3. **子代理（猫猫大脑）** 在独立会话中运行 `python3 trail/answer.py` 等待 `REQ`。每当猫猫在游戏里收到聊天或事件，Bot 会调用 `sol -p <上下文>`；子代理读到请求后，直接按项目协议输出 JSON 规划并交给 `python3 trail/answer.py <请求编号>`，猫猫随即在实服里真正执行动作。
4. **安全收工**：先让玩家与猫猫正常退出，再向 Paper 控制台发送 `save-all flush` → `stop`，等待三维度全部落盘后 `touch trail/mind/done` 通知子代理下班。

---

## 启动参考（Linux 沙箱 / WSL）

> 假设你已在 `journey/` 部署了 [mc-geminicat-companion](https://github.com/Baizhi-Angelica/mc-geminicat-companion)，并在 `trail/srv/` 准备好了 `paper-1.21.11.jar`，且将本目录 4 个文件拷贝至 `trail/` 并 `chmod +x trail/sol`。

### 1. 启动 Paper 实服

```bash
run=$(mktemp -d "$PWD/trail/play-XXXXXX")
mkfifo "$run/console" "$run/player"
exec 7<>"$run/console" 8<>"$run/player"

(cd trail/srv && exec java -Xms640M -Xmx1880M -jar paper-1.21.11.jar --nogui) <&7 >"$run/paper.log" 2>&1 &
jp=$!
# 等待 paper.log 出现 "Done ("
```

### 2. 准备猫猫大脑 IPC 队列

```bash
mkdir -p trail/mind
rm -f trail/mind/done
```

此时派发你的子代理（扮演猫猫大脑）运行：

```bash
python3 trail/answer.py
```

当终端打印 `REQ <id> ...` 时，子代理生成合法的猫猫规划 JSON，通过标准输入回传：

```bash
python3 trail/answer.py <id> <<'EOF'
{ ... }
EOF
```

### 3. 启动玩家 Dot 与猫猫 GeminiCat

```bash
node trail/dot.cjs <&8 >"$run/dot.log" 2>&1 &
dp=$!

COMPANION_ENV_FILE="$PWD/trail/game.env" \
DATA_DIR="$PWD/trail/data" \
AGY_BIN="$PWD/trail/sol" \
node journey/bot/src/index.js >"$run/cat.log" 2>&1 &
bp=$!
```

`trail/game.env` 最小离线配置示例（不含任何真实凭据）：

```dotenv
MC_HOST=127.0.0.1
MC_PORT=25565
MC_VERSION=1.21.11
MC_AUTH=offline
MC_USERNAME=GeminiCat
OWNER_USERNAME=Dot
PLANNER_BACKEND=agy
PLANNER_MODEL=custom-subagent
PLANNER_EFFORT=low
PLANNER_TIMEOUT_MS=45000
AGY_FALLBACK_MODELS=off
VOICE_ENABLED=false
BOT_CONTROL_PORT=8766
```

### 4. 主代理操作示例

```bash
# 查看位置、背包、附近实体、15x15 ASCII 小地图
printf '%s\n' 'loc();bag();see();view()' >&8

# 以冒号开头：在游戏内对猫猫说话
printf '%s\n' ':早安猫猫！今天咱们去河边钓鱼吧。' >&8

# 直接执行 Mineflayer 异步动作
printf '%s\n' 'await go(15, 63, 59, 1)' >&8
```

### 5. 安全存档停服

```bash
printf '%s\n' 'quit' >&8
kill "$bp" 2>/dev/null || true
echo 'save-all flush' >&7
sleep 3
echo 'stop' >&7
wait "$jp"
touch trail/mind/done
```

> ⚠️ **安全提示**：`dot.cjs` 会对来自命名管道的指令执行 `eval`，请**仅**在隔离的本地沙箱中使用，切勿将外部不可信输入（例如公网玩家的聊天内容）直接送入 `$run/player` 管道。
