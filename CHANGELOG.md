# 更新日志（Changelog）

> **注意**：`stepcode-CUA` 当前处于 **早期测试阶段（Beta / Experimental）**，接口、工具名与控制台 UI 可能会在后续版本中发生破坏性调整。

---

## `v0.3.2-beta` (2026-12-21) — MCP 全量原始抓包黑匣子 + 单窗口 1:1 高清采屏 + 5 步批次防线

- **新增全量无截断 MCP 抓包（`mcp_trace.jsonl` + 右侧控制台 `抓包` 标签页）**：完整记录 Step Code 发来的每一条 `tools/call` 原始入参与返回文本，支持一键展开排查指令遵循问题或复制全量 JSON。
- **自动单窗口高清聚焦采屏（默认开启）+ 2K 默认清晰度升级（`1280px / 0.82`）**：聚焦微信等桌面应用后自动只截取目标窗口本身（文字清晰度提升 4×+，彻底消除右侧控制台无限套娃干扰），并在文本头明确标注 `[WINDOW-SCOPED FRAME]` 坐标系与当前前景进程。
- **5 步批次防线**：`cua_act` 硬拒绝超过 5 步的盲目长宏，`SKILL.md` 强制要求发消息前核对窗口顶部联系人标题。

---

## `v0.3.1-beta` (2026-12-21) — Win32 强置顶激活、`focus_window` 原子动作与微信防盲扫加固

- 后端升级 Win32 强置顶与 `GetForegroundWindow()` 真前台校验，彻底解决后台 MCP 进程拉不起微信 4.0（被 Step Code 遮挡）并谎报 `OK` 导致反复 `inspect_region` 盲扫的问题；支持最大面积选主窗、最小化恢复与托盘快捷方式唤醒。
- `cua_act` 新增 `focus_window` 动作，支持把 `focus_window → click/press → paste` 绑在同一原子批次内执行；`SKILL.md` 新增微信 `Ctrl+F` 搜人与「连续 `cua_inspect_region` 不超 2 次」防盲扫约束。

---

## `v0.3.0-beta` (2026-12-21) — 外置任务清单与持久化笔记 (`cua_notebook`) + 右侧进度看板

### 新增功能
- **第 8 个 MCP 工具 `cua_notebook`**（复用 `win-cua-core` 共享 `TaskNotebook`，持久化至 `%APPDATA%\WinCUA\plugin_notebook.json`）：
  - 支持 `reset`、`set_plan`、`check`、`add_note`、`get` 五项操作；
  - 在多页/多帖子长任务中，把标题、作者、数据、链接等关键事实落盘保存，即使 Step Code 触发上下文 Compaction 也能通过 `cua_notebook(action="get")` 100% 无损恢复，彻底解决长程失忆与目标漂移。
- **右侧控制台新增「进度与笔记」标签页**：实时展示任务目标、清单完成进度条、勾选列表与无损笔记流，支持一键复制笔记或清空。
- **进程无锁优化与 Google Material Design 3 右侧控制台重设计**：
  - `/api/state` 改为无锁原子遥测 + 视觉状态缓存 + `notebook_rev` 增量跳过，彻底消除 MCP 执行期间的控制台卡顿；新增进程 PID / 运行时长 / MCP 调用计数与一键热重载端侧 ONNX 模型；
  - 控制台整体重构为 Google MD3 设计语言（浅灰表面层级 + 白色圆角卡片 + 矢量图标 + MD3 分段按钮与拨动开关 + 底部 Snackbar 自动保存），元素检查器支持**悬停实时在画面上高亮控件边界框**、画布点击涟漪动画、可直接在清单勾选或手动补充笔记。
- **更新 `SKILL.md`**：指导 Step Code 在长任务开局建清单、离页前记笔记、收尾前统一读回汇总。

---

## `v0.2.0-beta` (2026-12-21) — P0 架构三件套：原子化 `cua_act` 返图、红白十字准星回显与跨模型兼容

### 新增与优化
- **原子化 `cua_act`（执行 + 智能等待稳定 + 自动返回新截图）**：
  - `cua_act` 新增可选参数 `return_screenshot`（默认 `true`，可在控制台 `CUA 设置` 开关）与 `settle_ms`（默认 `250ms`，遇到 `open_url`/`open_app` 自动延展至 `850ms`），一次 MCP 往返同步完成执行、事件驱动等待画面稳定、返回新截图与 UIA/OCR 清单并自动释放黄框，多步任务轮次直接减半。
- **点击落点红白十字准星闭环纠偏**：
  - 在 `win-cua-core` 的 `som.rs` 实现零依赖 `<0.1ms` 白边红圈十字准星，每次点击后的下一帧自动标出上一拍落点，同步刷新到 Step Code 右侧控制台画面，模型可一眼发现点偏并立即修正。
  - 顺带统一重构 `observe()` 的覆盖层与 JPEG 缓存链路，修复新帧偶发漏画 100px 网格的隐藏缺陷。
- **跨模型容错加固**：
  - 帧坐标自动兼容 `[0.0, 1.0]` 小数比例坐标与像素坐标（`normalize_frame_coord`）；
  - 快捷键自动将 macOS 风格的 `cmd+c / cmd+l / cmd+shift+t` 映射为 Windows `ctrl+...`（防止模型按 `cmd+l` 误触发 `Win+L` 锁屏！），并确保异常路径强制释放修饰键；
  - 流式 DSL 解析自动清洗 Markdown 列表前缀（`1. ` / `- ` / `` ` ``）与中英文弯引号。

---

## `v0.1.1-beta` (2026-12-18) — 网页控制台「CUA 设置」面板与黄框自动释放

### 新增与优化
- **右侧网页控制台新增 `CUA 设置` 标签页**：支持可视化调整并持久化保存（`%APPDATA%\WinCUA\server_settings.json`）：
  - **采屏后自动释放（关闭桌面黄色边框）**：默认开启，每次 `cua_observe` / `cua_inspect_region` / 手动采屏完成后自动释放 WGC 会话，避免桌面一直挂着黄框；
  - 采屏分辨率宽度（`720px / 960px / 1280px`）与 JPEG 压缩质量滑块（`50% ~ 90%`）；
  - 100px 坐标网格开关、端侧 ONNX 视觉（OmniParser v2 + PP-OCRv5）开关、SoM `#id` 标注框开关；
  - 默认启动模式（`演练 / 后台 / 接管`）与控制台轮询刷新频率（`500ms ~ 3000ms`）；
  - 一键保存 / 恢复默认，并展示配置文件与端侧模型路径。

---

## `v0.1.0-beta` (2026-12-18) — 首个 Step Code 插件端测试版

### 新增功能
- **Step Code 声明式插件封装**
  - 新增 `step.plugin.json` 插件清单（ID: `opencua-windows`，声明 `skills` 与 `mcpServers.opencua`）。
  - 新增 `skills/opencua-windows/SKILL.md` 技能提示词，指导 Step Code 内置模型按「直达启动 → 100px 网格采屏 → 批量动作 → 1:1 局部放大 OCR → 释放采屏」的闭环执行任务。
  - 新增 `scripts/pack_zip.py` 便携 ZIP 打包与校验脚本（强制 POSIX `/` 路径、禁止 ZIP64、自动重开做 CRC 校验）。
- **单进程双通道 MCP + 右侧 Web 控制台后端（`win-cua-server --mcp`）**
  - 新增标准 MCP JSON-RPC 2.0 `stdio` 服务端，暴露 7 个工具：`cua_console_info`、`cua_list_windows`、`cua_set_mode`、`cua_observe`、`cua_inspect_region`、`cua_act`、`cua_release_capture`。
  - 同一进程内自动启动 `127.0.0.1:18765` 本地 HTTP 服务（端口占用时自动在 `18765..18780` 顺延），提供纯离线、零 CDN 依赖的浅色极简 CUA 控制台，适配 Step Code 右侧 `浏览器 (Ctrl+T)` 面板。
  - 支持 Step Code MCP 与右侧 Web 控制台实时状态共享：采屏画面自动同步、模式（`演练 / 后台 / 接管`）双向同步、MCP 调用事件流实时刷新、一键释放采屏边框与解除 `Esc × 2` 急停。

### 底层引擎继承（来自上游 `OpenCUA`）
- **端侧多模态视觉**：支持 OmniParser v2 `icon_detect` + PP-OCRv5 Mobile ONNX 融合识别与 `8×4` 脏块视频级缓存（无本地权重时自动降级 Windows WinRT OCR）。
- **键鼠与安全防线**：支持剪贴板安全粘贴中文（绕过输入法乱码）、UIA 控件直达、`Esc × 2` 全局低级键盘钩子急停。

### 已知问题（Beta）
- 首次连接控制台前，需先在 Step Code 中触发一次 `opencua` MCP 启动（或手动运行 `win-cua-server.exe`）。
- 未将 `win-cua-server.exe` 加入 `PATH` 时，需手动修改 `step.plugin.json` 中的 `command` 为本地绝对路径。
- 复杂动态网页（如无限瀑布流或自绘 Canvas）下仍可能出现坐标微偏，建议结合 `cua_inspect_region` 局部放大复核。
