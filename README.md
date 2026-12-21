# stepcode-CUA (`opencua-windows`)

> [!WARNING]
> **测试版声明（Experimental / Beta Notice）**
> 本项目当前为 **`v0.1.0-beta` 早期实验性测试版**，仅作为将 Windows Computer-Use Agent（CUA）能力接入 **Step Code** 的技术探索与验证尝试。
> 项目目前仍存在较多已知与未知 Bug（包括但不限于高 DPI / 多屏坐标偏移、部分 Electron/Web 复杂控件识别不稳定、权限隔离窗口无法操作、极端场景下采屏边框残留等），**请勿用于生产环境或无人值守的高危操作**，使用前请务必了解 `Esc × 2` 全局急停机制。

**stepcode-CUA** 是基于开源项目 [OpenCUA (WinCUA)](https://github.com/Zgh332358/OpenCUA) 独立封装的 **Step Code 兼容插件端**。它通过标准 **MCP (`stdio`)** 将本地低延迟 Windows 桌面感知与操控引擎接入 Step Code，并在同一进程内提供可嵌入 Step Code 右侧 **`浏览器 (Ctrl+T)`** 面板的**实时 CUA 控制台**。

---

## 核心特性

1. **原生兼容 Step Code 声明式插件规范**
   - 遵循 `step.plugin.json` + `skills/opencua-windows/SKILL.md` + `mcpServers (stdio)` 标准格式。
   - 直接复用 Step Code 内置模型（如 `step-5`）作为大脑，**无需在插件内重复配置 LLM API Key**。
2. **可嵌入 Step Code 右侧栏的实时 CUA 控制台**
   - MCP 服务启动时自动在同一进程内挂载纯离线轻量化 Web 控制台（默认 `http://127.0.0.1:18765`，端口冲突时自动顺延）。
   - 在 Step Code 右侧面板按 `Ctrl + T` 打开内置 **`浏览器`** 标签访问该地址，即可实时查看：
     - 带 100px 坐标网格的实时采屏画面（支持悬停读坐标、点击画布手动干预）
     - 双向同步的执行模式切换（`演练 Dry-run` / `后台 Background` / `接管 Drive`）
     - Step Code 每一次 MCP 工具调用的实时执行流与毫秒级耗时
     - 端侧识别到的 UIA 控件与 OCR 文字检索列表
     - `Esc × 2` 急停状态与「释放采屏（关闭黄色边框）」快捷按钮
3. **端侧多模态感知与防幻觉工具链（7 个 MCP 工具）**
   - `cua_console_info`：查询控制台 URL、当前执行模式、急停状态与端侧 ONNX 视觉模型就绪状态
   - `cua_list_windows`：枚举当前所有可见顶层 Windows 窗口（`hwnd` / `pid` / 标题 / 坐标）
   - `cua_set_mode`：切换 `dry_run` / `background` / `drive` 模式或解除 `Esc × 2` 急停锁定
   - `cua_observe`：960p 采屏 + 100px 坐标网格 + UIA + 端侧 OmniParser v2 + PP-OCRv5 Mobile 融合感知
   - `cua_inspect_region`：1:1 原生分辨率无损局部放大 + 专用 OCR（用于读取长帖正文、密集表格与小字）
   - `cua_act`：顺序执行批量 GUI 动作（`click` / `double_click` / `right_click` / `scroll` / `paste` / `type` / `press` / `open_url` / `open_app` / `element_press` / `element_type` / `wait`）
   - `cua_release_capture`：立即释放 `Windows.Graphics.Capture` 会话，关闭桌面黄色采屏边框

---

## 迭代版本记录（Testing / Beta）

完整变更日志见 [CHANGELOG.md](./CHANGELOG.md)。

| 版本 | 状态 | 发布日期 | 核心迭代内容 |
| :--- | :--- | :--- | :--- |
| **`v0.3.2-beta`** | **当前测试版** | 2026-12-21 | 内置全量 MCP 抓包黑匣子（`mcp_trace.jsonl` + 控制台「抓包」页）、单窗口 1:1 高清聚焦采屏（消除 2K 模糊与右侧套娃）、Win32 强置顶、Google MD3 控制台与 5 步批次防线 |
| `v0.3.0-beta` | 测试版 | 2026-12-21 | 新增第 8 个 MCP 工具 `cua_notebook`（持久化任务清单 + 无损笔记，防 Step Code 上下文压缩失忆）与右侧控制台 **「进度与笔记」** 实时看板 |
| `v0.2.0-beta` | 测试版 | 2026-12-21 | 吸收 MiniSkydive P0 工程三件套：`cua_act` 原子化执行+等待稳定+自动返回新图（砍半多步轮次）、点击后红白十字准星视觉纠偏、`[0..1]` 小数坐标与 `cmd+ → ctrl+` 防误锁屏映射 |
| `v0.1.1-beta` | 测试版 | 2026-12-18 | 右侧网页控制台新增 **`CUA 设置`** 面板（持久化至 `%APPDATA%\WinCUA\server_settings.json`），默认开启**采屏后自动释放桌面黄色边框**，支持实时调整分辨率、JPEG 质量、100px 网格、端侧 ONNX 开关与刷新频率 |
| `v0.1.0-beta` | 测试版 | 2026-12-18 | 独立拆分 Step Code 插件端：`step.plugin.json` + `SKILL.md` + `win-cua-server --mcp` 7 工具 `stdio` MCP 服务 + 适配 Step Code 右侧 `浏览器 (Ctrl+T)` 面板的浅色实时 Web 控制台 + 便携 ZIP 打包脚本 |
| `engine-0.4.x` *(上游 OpenCUA)* | 实验底座 | 2026-12-18 | 嫁接 Freefall 三大架构精华（逐行流式 DSL、`stale_target` 执行前复核、离线仿真测试套件），并修复 XML `<tool_call>` 提前终止交付 Bug |
| `engine-0.3.x` *(上游 OpenCUA)* | 实验底座 | 2026-12-17 | 接入端侧 ONNX 视觉管线（OmniParser v2 `icon_detect` + 官方 PP-OCRv5 Mobile + `8×4` 脏块视频级缓存）与 100px 坐标网格 |
| `engine-0.2.x` *(上游 OpenCUA)* | 实验底座 | 2026-12-17 | 统一 ReAct 调度、Drive 模式键鼠底层加固（剪贴板安全粘贴中文 + 焦点稳定延迟）与 `Esc × 2` 全局安全急停钩子 |

---

## 目录结构

```text
stepcode-CUA/
├── step.plugin.json                 # Step Code 声明式插件清单（MCP + Skill）
├── skills/
│   └── opencua-windows/
│       └── SKILL.md                 # 注入 Step Code 的 OpenCUA 操作规范技能
├── scripts/
│   └── pack_zip.py                  # 生成符合 Step Code 规范的便携导入 ZIP（POSIX / 路径 + CRC 校验）
├── CHANGELOG.md                     # 详细版本迭代与已知限制记录
└── README.md
```

---

## 安装与使用指南

### 前置依赖（Windows 10 / 11）

本插件的本地 MCP 后端由 Rust 引擎二进制 `win-cua-server.exe` 驱动：

1. 从上游仓库 [Zgh332358/OpenCUA](https://github.com/Zgh332358/OpenCUA) 编译 Release 版后端：
   ```powershell
   cargo build --release -p win-cua-server
   ```
2. 将生成的 `target\release\win-cua-server.exe` 所在目录加入系统 `PATH`（或在导入前把 `step.plugin.json` 中 `mcpServers.opencua.command` 改为该 `.exe` 的绝对正斜杠路径，例如 `D:/path/to/win-cua-server.exe`）。
3. *(推荐)* 如需启用端侧 `OmniParser v2 + PP-OCRv5 Mobile`，将 ONNX 权重放置于 `%APPDATA%\WinCUA\models\`（未安装时会自动降级为 Windows 原生 WinRT OCR）。

### 导入 Step Code 并打开右侧控制台

1. **打包便携 ZIP**：
   ```powershell
   python scripts/pack_zip.py
   ```
   会在当前目录生成 `opencua-windows-0.1.0-beta.zip`。
2. **在 Step Code 中导入**：
   - 点击左侧 **`拓展市场`** → **`新建`** → **`导入插件`**，选择生成的 ZIP 包并启用。
   - 在对话框输入 `/mcp` 验证 `opencua` 已连接并加载 7 个工具。
3. **在右侧面板打开 CUA 控制台**：
   - 在 Step Code 右侧栏点击 **`浏览器`**（快捷键 **`Ctrl + T`**）。
   - 访问地址：`http://127.0.0.1:18765`
4. **开始测试**：
   - 新建任务，直接输入自然语言指令，例如：
     > 调用 `cua_console_info` 检查 OpenCUA 状态，并用 `cua_observe` 截取当前桌面，告诉我桌面上打开了哪些窗口。

---

## 已知限制与安全提示（测试版必读）

- **UIPI 权限边界**：非管理员权限运行时，无法向以管理员身份启动的窗口发送键鼠事件（可在控制台或返回结果中的 `foreground_elevated` 字段查看提示）。
- **无原生侧栏 SDK**：Step Code 暂未开放自定义插件侧栏 UI SDK，因此控制台通过内置 `浏览器 (Ctrl+T)` 面板承载。
- **高危操作防线**：请勿在未监督状态下对支付、删除、外发消息等高危界面开启 `接管 (Drive)` 模式；随时可**连按两次 `Esc`** 立即急停。
- **平台限制**：仅支持 Windows 10 / 11（依赖 WGC、UIA、WinRT OCR 与 Win32 `SendInput`）。

---

## 相关仓库

- 桌面独立客户端与 Rust 核心引擎：[Zgh332358/OpenCUA](https://github.com/Zgh332358/OpenCUA)
