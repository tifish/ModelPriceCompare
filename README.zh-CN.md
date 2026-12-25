# 模型 Token 价格比较（人民币）

[English](README.md) | [中文](README.zh-CN.md) | 交互式网页（可排序、按提供方筛选）：[tifish.github.io/ModelPriceCompare](https://tifish.github.io/ModelPriceCompare/)

生成日期：2026-12-26

所有价格统一为人民币约价 / 1M tokens。主表统一采用海外 API 美元价格，按 `1 USD = 6.7030 CNY` 近似换算。倍率按每个价格类别分别计算，以该类别中最便宜的模型作为 `1.00x`：Xiaomi MiMo-V2.6-Flash 为缓存命中和输出基准（美元 0.0028 和 0.28），GPT-6 Luna（短上下文）与 Claude Haiku 5.5（短上下文）并列输入基准（美元 0.10）。

| 提供方 | 模型 | 命中倍率 | 输入缓存命中 | 未命中倍率 | 输入缓存未命中 | 输出倍率 | 输出 | 价格口径 |
|---|---|---:|---:|---:|---:|---:|---:|---|
| OpenAI | GPT-6 Astra（长上下文） | 714.29x | ¥13.41 | 200.00x | ¥134.06 | 267.86x | ¥502.73 | Standard API >272K input tokens |
| xAI | Grok 4.7（长上下文） | 357.14x | ¥6.70 | 40.00x | ¥26.81 | 42.86x | ¥80.44 | Standard global API >=200K input tokens |
| xAI | Grok 4.6（长上下文） | 357.14x | ¥6.70 | 40.00x | ¥26.81 | 42.86x | ¥80.44 | Standard global API >=200K input tokens |
| Anthropic | Claude Fable 5 | 357.14x | ¥6.70 | 100.00x | ¥67.03 | 178.57x | ¥335.15 | Standard Claude API global routing |
| Anthropic | Claude Mythos 5 | 357.14x | ¥6.70 | 100.00x | ¥67.03 | 178.57x | ¥335.15 | Standard Claude API global routing limited availability |
| OpenAI | GPT-5.5（长上下文） | 357.14x | ¥6.70 | 100.00x | ¥67.03 | 160.71x | ¥301.64 | Standard API >272K input tokens |
| OpenAI | GPT-6 Astra（短上下文） | 357.14x | ¥6.70 | 100.00x | ¥67.03 | 178.57x | ¥335.15 | Standard API <=272K input tokens |
| OpenAI | GPT-5.6 Sol（长上下文） | 357.14x | ¥6.70 | 100.00x | ¥67.03 | 160.71x | ¥301.64 | Standard API >272K input tokens |
| OpenAI | GPT-6.2 Astra（长上下文） | 285.71x | ¥5.36 | 160.00x | ¥107.25 | 214.29x | ¥402.18 | Standard API >272K input tokens |
| OpenAI | GPT-6.3 Astra（长上下文） | 285.71x | ¥5.36 | 160.00x | ¥107.25 | 214.29x | ¥402.18 | Standard API >272K input tokens |
| xAI | Grok 4.5（长上下文） | 214.29x | ¥4.02 | 40.00x | ¥26.81 | 42.86x | ¥80.44 | Standard global API >=200K input tokens |
| xAI | Grok 4.7（短上下文） | 178.57x | ¥3.35 | 20.00x | ¥13.41 | 21.43x | ¥40.22 | Standard global API <200K input tokens |
| xAI | Grok 4.6（短上下文） | 178.57x | ¥3.35 | 20.00x | ¥13.41 | 21.43x | ¥40.22 | Standard global API <200K input tokens |
| Anthropic | Claude Opus 4.7 | 178.57x | ¥3.35 | 50.00x | ¥33.52 | 89.29x | ¥167.58 | Standard Claude API global routing |
| Anthropic | Claude Opus 4.8 | 178.57x | ¥3.35 | 50.00x | ¥33.52 | 89.29x | ¥167.58 | Standard Claude API global routing |
| Anthropic | Claude Opus 5 | 178.57x | ¥3.35 | 50.00x | ¥33.52 | 89.29x | ¥167.58 | Standard Claude API global routing |
| OpenAI | GPT-5.4（长上下文） | 178.57x | ¥3.35 | 50.00x | ¥33.52 | 80.36x | ¥150.82 | Standard API >272K input tokens |
| OpenAI | GPT-5.5（短上下文） | 178.57x | ¥3.35 | 50.00x | ¥33.52 | 107.14x | ¥201.09 | Standard API <=272K input tokens |
| OpenAI | GPT-5.6 Sol（短上下文） | 178.57x | ¥3.35 | 50.00x | ¥33.52 | 107.14x | ¥201.09 | Standard API <=272K input tokens |
| OpenAI | GPT-6 Sol（长上下文） | 142.86x | ¥2.68 | 40.00x | ¥26.81 | 53.57x | ¥100.55 | Standard API >272K input tokens |
| OpenAI | GPT-5.6 Terra（长上下文） | 142.86x | ¥2.68 | 40.00x | ¥26.81 | 64.29x | ¥120.65 | Standard API >272K input tokens |
| OpenAI | GPT-6.2 Astra（短上下文） | 142.86x | ¥2.68 | 80.00x | ¥53.62 | 142.86x | ¥268.12 | Standard API <=272K input tokens |
| OpenAI | GPT-6.3 Astra（短上下文） | 142.86x | ¥2.68 | 80.00x | ¥53.62 | 142.86x | ¥268.12 | Standard API <=272K input tokens |
| xAI | Grok 4.5（短上下文） | 107.14x | ¥2.01 | 20.00x | ¥13.41 | 21.43x | ¥40.22 | Standard global API <200K input tokens |
| Z.AI | GLM-5.4 | 92.86x | ¥1.74 | 14.00x | ¥9.38 | 15.71x | ¥29.49 | Standard API |
| OpenAI | GPT-5.4（短上下文） | 89.29x | ¥1.68 | 25.00x | ¥16.76 | 53.57x | ¥100.55 | Standard API <=272K input tokens |
| Anthropic | Claude Fable 5.1 | 89.29x | ¥1.68 | 100.00x | ¥67.03 | 178.57x | ¥335.15 | Standard Claude API global routing |
| Anthropic | Claude Mythos 5.1 | 89.29x | ¥1.68 | 100.00x | ¥67.03 | 178.57x | ¥335.15 | Standard Claude API global routing |
| Anthropic | Claude Opus 5.5 | 71.43x | ¥1.34 | 40.00x | ¥26.81 | 71.43x | ¥134.06 | Standard Claude API global routing |
| OpenAI | GPT-6 Sol（短上下文） | 71.43x | ¥1.34 | 20.00x | ¥13.41 | 35.71x | ¥67.03 | Standard API <=272K input tokens |
| Anthropic | Claude Sonnet 5 | 71.43x | ¥1.34 | 20.00x | ¥13.41 | 35.71x | ¥67.03 | Standard Claude API global routing |
| OpenAI | GPT-5.6 Terra（短上下文） | 71.43x | ¥1.34 | 20.00x | ¥13.41 | 42.86x | ¥80.44 | Standard API <=272K input tokens |
| OpenAI | GPT-6.1 Sol（长上下文） | 71.43x | ¥1.34 | 40.00x | ¥26.81 | 53.57x | ¥100.55 | Standard API >272K input tokens |
| Moonshot AI / Kimi | Kimi K3.1 Pro | 71.43x | ¥1.34 | 20.00x | ¥13.41 | 35.71x | ¥67.03 | Standard API |
| Moonshot AI / Kimi | Kimi K3.1 Pro Highspeed | 71.43x | ¥1.34 | 40.00x | ¥26.81 | 71.43x | ¥134.06 | Standard API |
| Anthropic | Claude Fable 5.2 | 71.43x | ¥1.34 | 80.00x | ¥53.62 | 142.86x | ¥268.12 | Standard Claude API global routing |
| Anthropic | Claude Mythos 5.2 | 71.43x | ¥1.34 | 80.00x | ¥53.62 | 142.86x | ¥268.12 | Standard Claude API global routing limited availability |
| OpenAI | GPT-6.2 Sol（长上下文） | 71.43x | ¥1.34 | 40.00x | ¥26.81 | 53.57x | ¥100.55 | Standard API >272K input tokens |
| Google | Gemini Carbon | 71.43x | ¥1.34 | 40.00x | ¥26.81 | 71.43x | ¥134.06 | Standard paid tier |
| Anthropic | Claude Opus 5.6 | 71.43x | ¥1.34 | 40.00x | ¥26.81 | 71.43x | ¥134.06 | Standard Claude API global routing |
| Google | Gemini Neon | 53.57x | ¥1.01 | 30.00x | ¥20.11 | 53.57x | ¥100.55 | Standard paid tier |
| Anthropic | Claude Sonnet 5.5 | 35.71x | ¥0.67 | 20.00x | ¥13.41 | 35.71x | ¥67.03 | Standard Claude API global routing |
| OpenAI | GPT-6.1 Sol（短上下文） | 35.71x | ¥0.67 | 20.00x | ¥13.41 | 35.71x | ¥67.03 | Standard API <=272K input tokens |
| OpenAI | GPT-6.1 Terra（长上下文） | 35.71x | ¥0.67 | 20.00x | ¥13.41 | 26.79x | ¥50.27 | Standard API >272K input tokens |
| OpenAI | GPT-6.2 Sol（短上下文） | 35.71x | ¥0.67 | 20.00x | ¥13.41 | 35.71x | ¥67.03 | Standard API <=272K input tokens |
| Anthropic | Claude Sonnet 5.6 | 35.71x | ¥0.67 | 20.00x | ¥13.41 | 35.71x | ¥67.03 | Standard Claude API global routing |
| OpenAI | GPT-5.4 Mini | 26.79x | ¥0.50 | 7.50x | ¥5.03 | 16.07x | ¥30.16 | Standard API short context |
| Google | Gemini Hydrogen | 26.79x | ¥0.50 | 15.00x | ¥10.05 | 26.79x | ¥50.27 | Standard paid tier |
| Google | Gemini Helium | 26.79x | ¥0.50 | 15.00x | ¥10.05 | 26.79x | ¥50.27 | Standard paid tier |
| Anthropic | Claude Haiku 5.5（长上下文） | 17.86x | ¥0.34 | 5.00x | ¥3.35 | 8.93x | ¥16.76 | Standard Claude API global routing >100K input tokens |
| OpenAI | GPT-6.1 Terra（短上下文） | 17.86x | ¥0.34 | 10.00x | ¥6.70 | 17.86x | ¥33.52 | Standard API <=272K input tokens |
| OpenAI | GPT-5.6 Luna（长上下文） | 14.29x | ¥0.27 | 4.00x | ¥2.68 | 6.43x | ¥12.07 | Standard API >272K input tokens |
| Xiaomi MiMo | Xiaomi MiMo-V2.6-Pro-UltraSpeed | 12.86x | ¥0.24 | 43.50x | ¥29.16 | 31.07x | ¥58.32 | Overseas real-time API |
| OpenAI | GPT-6 Luna（长上下文） | 7.14x | ¥0.13 | 2.00x | ¥1.34 | 2.68x | ¥5.03 | Standard API >272K input tokens |
| OpenAI | GPT-5.6 Luna（短上下文） | 7.14x | ¥0.13 | 2.00x | ¥1.34 | 4.29x | ¥8.04 | Standard API <=272K input tokens |
| OpenAI | GPT-6 Luna（短上下文） | 3.57x | ¥0.07 | 1.00x | ¥0.67 | 1.79x | ¥3.35 | Standard API <=272K input tokens |
| Anthropic | Claude Haiku 5.5（短上下文） | 3.57x | ¥0.07 | 1.00x | ¥0.67 | 1.79x | ¥3.35 | Standard Claude API global routing <=100K input tokens |
| DeepSeek | DeepSeek V4.1 Flash (peak) | 2.14x | ¥0.04 | 3.00x | ¥2.01 | 4.29x | ¥8.04 | Standard API peak |
| Xiaomi MiMo | Xiaomi MiMo-V2.6-Pro | 1.29x | ¥0.02 | 4.35x | ¥2.92 | 3.11x | ¥5.83 | Overseas real-time API |
| DeepSeek | DeepSeek V4.1 Flash (off-peak) | 1.07x | ¥0.02 | 1.50x | ¥1.01 | 2.14x | ¥4.02 | Standard API off-peak |
| Xiaomi MiMo | Xiaomi MiMo-V2.6-Flash | 1.00x | ¥0.02 | 1.40x | ¥0.94 | 1.00x | ¥1.88 | Overseas real-time API |

## 重要说明

- 2026-12-26 复核了全部八家厂商。价格表仍覆盖 43 款模型、61 条计费记录，未发现符合收录条件的新模型、已收录模型弃用或缓存命中、输入和输出 token 单价变化。已核对 OpenAI Standard 长短上下文表、模型目录与弃用日程（价格与目录全文未变，弃用表格与可读文本未变；专用网络安全模型 `gpt-6.2-cyber`/`gpt-6-cyber`/`gpt-5.6-cyber`、按会话时长计费的 `GPT-Live-1.2`、纯图像模型 `GPT-Image-2.6 Sunburst`/`Flare` 及官方目录中无独立条目的 Healthcare/Legal 配置继续排除）、Claude 全球价格与目录（仅 HTML 标记与属性变动，全部表格文本与可读文本未变）、DeepSeek 峰谷价格（`DeepSeek-V4.1-Flash-1214`；仅顶部公告横幅与已排除的 Search API 行补充图像搜索支持说明，模型 token 单价未变）、Z.AI 最新系列价格（`GLM-5.4`）、Google Gemini 4 Standard 价格、目录与弃用日程（`Gemini Live 1`、`Gemini Live Duplex 1`、`Gemini Decision 2`、`Gemini Decision 1`、`Gemini Transcribe 1`、`Gemini Transcribe Live 1`、`Gemini Nano Banana 3`、`Gemini 4 Live`、`Gemini 4 Live Translate` 继续排除；2027-01-12 缓存写入计费预告不影响当前单价）、Moonshot AI / Kimi 内嵌 DocTable 各列与数据行、模型目录及 `kimi-k3-2-flash` 指南页（`Kimi K3.2 Flash` 仍明确标注尚未在 Kimi API 平台开放、需联系销售获取访问权限，且未列入可用 Model List，继续暂予排除；`Kimi K3.1 Pro` 与 `Kimi K3.1 Pro Highspeed` 仍为当前最新可用 Kimi API 系列且单价未变）、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录。最新系列范围与排除项均无变化。美元兑人民币参考汇率仍为 6.7030（美联储 H.10 于 2026-12-21 发布，观测日期为 2026-12-18）。全部 18 个官方来源（17 个常规来源及 `kimi-k3-2-flash` 指南页）均首次抓取成功。本地在 PowerShell 中尝试通过 `python -c` 读取上一快照来源 URL 时因嵌套引号触发解析错误；已在 `scripts/fetch_sources.py` 中固化输出目录 `sources.json` 清单与 `--from-previous DIR` 复用选项，并补充回归测试与流程文档。因发生过已恢复的本地命令错误，本次不自动 settle。

- 2026-12-25 复核了全部八家厂商。价格表仍覆盖 43 款模型、61 条计费记录，未发现符合收录条件的新模型、已收录模型弃用或缓存命中、输入和输出 token 单价变化。已核对 OpenAI Standard 长短上下文表、模型目录与弃用日程（价格、目录与弃用表格均未变；专用网络安全模型 `gpt-6.2-cyber`/`gpt-6-cyber`/`gpt-5.6-cyber`、按会话时长计费的 `GPT-Live-1.2`、纯图像模型 `GPT-Image-2.6 Sunburst`/`Flare` 及官方目录中无独立条目的 Healthcare/Legal 配置继续排除）、Claude 全球价格与目录（全部表格文本未变，仅模型总览末尾新增 `Log in` 文本）、DeepSeek 峰谷价格（`DeepSeek-V4.1-Flash-1214`）、Z.AI 最新系列价格（`GLM-5.4`）、Google Gemini 4 Standard 价格、目录与弃用日程（`Gemini Live 1`、`Gemini Live Duplex 1`、`Gemini Decision 2`、`Gemini Decision 1`、`Gemini Transcribe 1`、`Gemini Transcribe Live 1`、`Gemini Nano Banana 3`、`Gemini 4 Live`、`Gemini 4 Live Translate` 继续排除；2027-01-12 缓存写入计费预告不影响当前单价）、Moonshot AI / Kimi 内嵌 DocTable 各列与数据行、模型目录及 `kimi-k3-2-flash` 指南页（`Kimi K3.2 Flash` 仍明确标注尚未在 Kimi API 平台开放、需联系销售获取访问权限，且未列入可用 Model List，继续暂予排除；`Kimi K3.1 Pro` 与 `Kimi K3.1 Pro Highspeed` 仍为当前最新可用 Kimi API 系列且单价未变）、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录。最新系列范围与排除项均无变化。美元兑人民币参考汇率仍为 6.7030（美联储 H.10 于 2026-12-21 发布，观测日期为 2026-12-18）。全部 18 个官方来源（17 个常规来源及 `kimi-k3-2-flash` 指南页）均首次抓取成功。

- 2026-12-24 复核了全部八家厂商。价格表仍覆盖 43 款模型、61 条计费记录，未发现符合收录条件的新模型、已收录模型弃用或缓存命中、输入和输出 token 单价变化。已核对 OpenAI Standard 长短上下文表、模型目录与弃用日程（价格与目录未变，弃用表格未变仅新增侧边栏项；专用网络安全模型 `gpt-6.2-cyber`/`gpt-6-cyber`/`gpt-5.6-cyber`、按会话时长计费的 `GPT-Live-1.2`、纯图像模型 `GPT-Image-2.6 Sunburst`/`Flare` 及官方目录中无独立条目的 Healthcare/Legal 配置继续排除）、Claude 全球价格与目录（全部表格文本未变，仅模型总览侧边栏结构化输出导航调整）、DeepSeek 峰谷价格（`DeepSeek-V4.1-Flash-1214`）、Z.AI 最新系列价格（`GLM-5.4`）、Google Gemini 4 Standard 价格、目录与弃用日程（`Gemini Live 1`、`Gemini Live Duplex 1`、`Gemini Decision 2`、`Gemini Decision 1`、`Gemini Transcribe 1`、`Gemini Transcribe Live 1`、`Gemini Nano Banana 3`、`Gemini 4 Live`、`Gemini 4 Live Translate` 继续排除；2027-01-12 缓存写入计费预告不影响当前单价）、Moonshot AI / Kimi 内嵌 DocTable 各列与数据行、模型目录及 `kimi-k3-2-flash` 指南页（`Kimi K3.2 Flash` 仍明确标注尚未在 Kimi API 平台开放、需联系销售获取访问权限，且未列入可用 Model List，继续暂予排除；`Kimi K3.1 Pro` 与 `Kimi K3.1 Pro Highspeed` 仍为当前最新可用 Kimi API 系列且单价未变）、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录。最新系列范围与排除项均无变化。美元兑人民币参考汇率仍为 6.7030（美联储 H.10 于 2026-12-21 发布，观测日期为 2026-12-18）。全部 18 个官方来源（17 个常规来源及 `kimi-k3-2-flash` 指南页）均首次抓取成功。

- 2026-12-23 复核了全部八家厂商。新增 Anthropic Claude Opus 5.6（`claude-opus-5-6`）与 Claude Sonnet 5.6（`claude-sonnet-5-6`），均于 2026-12-21 发布为当前最新正式版模型，经官方 Claude 价格页、模型总览及模型详情页确认：Standard Claude API 全球路由缓存命中／输入／输出单价分别为 Opus 5.6 USD 0.20/4/20 / 1M tokens（缓存读取 0.05x；5 分钟／1 小时缓存写入 USD 5/8 及 Google Cloud Fast mode USD 8/40 排除）与 Sonnet 5.6 USD 0.10/2/10 / 1M tokens（缓存读取 0.05x；5 分钟／1 小时缓存写入 USD 2.50/4 排除），均支持 1M 上下文、128K 最大输出与常开自适应思考（Batch 与 US-only inference 加价排除）。既有 `Claude Opus 5.5` 与 `Claude Sonnet 5.5` 移至 Additional models，仍保持活跃未弃用且单价不变。价格表更新为覆盖 43 款模型、61 条计费记录，各列倍率基准不变。其余厂商与模型均无其他符合收录条件的新模型、已收录模型弃用或缓存命中、输入和输出 token 单价变化：OpenAI 在 Cyber — Trusted Access: Daybreak 下新增的专用网络安全模型 `GPT-6.2 Cyber`（`gpt-6.2-cyber`）与 `gpt-6-cyber`、`gpt-5.6-cyber`、`GPT-Live-1.2`、纯图像模型 `GPT-Image-2.6 Sunburst`/`Flare` 及官方目录中无独立条目的 Healthcare/Legal 配置一同排除，弃用表格未变；DeepSeek（`DeepSeek-V4.1-Flash-1214` 峰谷单价未变）；Z.AI（`GLM-5.4` 最新系列价格未变）；Google Gemini 4（Standard 价格、目录与弃用日程未变，已排除模型及 2027-01-12 缓存写入计费预告未变）；Moonshot AI / Kimi（内嵌 DocTable 新增的 `Kimi K3.2 Flash`（`kimi-k3.2-flash`，标价缓存命中／输入／输出 USD 0.006/0.30/1.20 / 1M tokens、5 分钟／1 小时缓存写入 USD 0.30/0.60）在价格页与指南页均明确标注尚未在 Kimi API 平台开放、需联系销售获取访问权限，且未列入当前可用 Model List，暂予排除直至平台 API 开放；`Kimi K3.1 Pro` 与 `Kimi K3.1 Pro Highspeed` 仍为当前最新可用 Kimi API 系列且单价未变）；小米 MiMo（海外实时价格未变）；xAI（全球上下文分层与目录未变）。美元兑人民币参考汇率更新为 6.7030（美联储 H.10 于 2026-12-21 发布，观测日期为 2026-12-18），并重算人民币约价。全部 20 个官方来源（17 个常规来源及 `claude-opus-5-6`、`claude-sonnet-5-6`、`kimi-k3-2-flash` 详情页）均首次抓取成功。因存在新增模型，本次不自动 settle。

- 2026-12-22 复核了全部八家厂商。价格表仍覆盖 41 款模型、59 条计费记录，未发现符合收录条件的新模型、已收录模型弃用或缓存命中、输入和输出 token 单价变化。已核对 OpenAI Standard 长短上下文表、模型目录与弃用日程（Legal model configurations 下新增的 `gpt-6.3-astra-law` 在官方目录中无独立条目，与既有 Legal/Healthcare 配置、按会话时长计费的 `GPT-Live-1.2` 及纯图像模型 `GPT-Image-2.6 Sunburst`/`Flare` 一同排除；弃用表格未变，仅更新侧边栏与迁移指南正文）、Claude 全球价格与目录（仅侧边栏导航调整，全部表格文本未变）、DeepSeek 峰谷价格（`DeepSeek-V4.1-Flash-1214`）、Z.AI 最新系列价格（`GLM-5.4`）、Google Gemini 4 Standard 价格、目录与弃用日程（仅已排除的 `gemini-live-duplex-1` 待机计费说明更新为已上线 WebRTC；`Gemini Live 1`、`Gemini Live Duplex 1`、`Gemini Decision 2`、`Gemini Decision 1`、`Gemini Transcribe 1`、`Gemini Transcribe Live 1`、`Gemini Nano Banana 3`、`Gemini 4 Live`、`Gemini 4 Live Translate` 继续排除；2027-01-12 缓存写入计费预告不影响当前单价）、Moonshot AI / Kimi 内嵌 DocTable 各列与数据行及模型目录、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录。最新系列范围与排除项均无变化。美元兑人民币参考汇率仍为 6.6808（美联储 H.10 于 2026-12-14 发布，观测日期为 2026-12-11）。全部 17 个官方来源均首次抓取成功。

- 2026-12-21 复核了全部八家厂商。价格表仍覆盖 41 款模型、59 条计费记录，未发现符合收录条件的新模型、已收录模型弃用或缓存命中、输入和输出 token 单价变化。已核对 OpenAI Standard 长短上下文表、模型目录与弃用日程（按会话时长计费的 `GPT-Live-1.2`、纯图像模型 `GPT-Image-2.6 Sunburst`/`Flare` 及官方目录中无独立条目的 Healthcare/Legal 配置继续排除）、Claude 全球价格与目录（仅部署 ID 与 nonce 变动，全部表格与可读文本未变）、DeepSeek 峰谷价格（`DeepSeek-V4.1-Flash-1214`）、Z.AI 最新系列价格（`GLM-5.4`）、Google Gemini 4 Standard 价格、目录与弃用日程（仅 nonce 与 scope-ID 变动；`Gemini Live 1`、`Gemini Live Duplex 1`、`Gemini Decision 2`、`Gemini Decision 1`、`Gemini Transcribe 1`、`Gemini Transcribe Live 1`、`Gemini Nano Banana 3`、`Gemini 4 Live`、`Gemini 4 Live Translate` 继续排除；2027-01-12 缓存写入计费预告不影响当前单价）、Moonshot AI / Kimi 内嵌 DocTable 各列与数据行及模型目录、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录。最新系列范围与排除项均无变化。美元兑人民币参考汇率仍为 6.6808（美联储 H.10 于 2026-12-14 发布，观测日期为 2026-12-11）。全部 17 个官方来源均首次抓取成功。本地临时核验脚本在复核 `.clean` 差异并单参调用 `is_empty_spa_shell(raw)` 时触发了 `TypeError`；已在 `scripts/inspect_sources.py` 中将 `is_empty_spa_shell(raw, text=None)` 的 `text` 参数设为可选，并在 `--previous` 对比中直接输出 `Readable text unchanged:`，同时补充回归测试与流程文档。因发生过已恢复的本地脚本错误，本次不自动 settle。

- 2026-12-20 复核了全部八家厂商。价格表仍覆盖 41 款模型、59 条计费记录，未发现符合收录条件的新模型、已收录模型弃用或缓存命中、输入和输出 token 单价变化。Google 在官方价格、模型目录和弃用日程页面中将 `Gemini 4 Carbon`、`Gemini 4 Neon`、`Gemini 4 Hydrogen` 的官方显示名统一简写为 `Gemini Carbon`（`gemini-4-carbon`）、`Gemini Neon`（`gemini-4-neon`）与 `Gemini Hydrogen`（`gemini-4-hydrogen`），与 Gemini 4 系列下的 `Gemini Helium` 保持一致（模型 ID 与单价均未变），已同步更新 `models.txt`、CSV、双语价格表及网页中的显示名称。已核对 OpenAI Standard 长短上下文表、模型目录与弃用日程（价格与目录未变，弃用页仅新增 4 项预置代理侧边栏链接；按会话时长计费的 `GPT-Live-1.2`、纯图像模型 `GPT-Image-2.6 Sunburst`/`Flare` 及官方目录中无独立条目的 Healthcare/Legal 配置继续排除）、Claude 全球价格与目录（仅页眉与侧边栏导航调整，全部表格文本未变）、DeepSeek 峰谷价格（`DeepSeek-V4.1-Flash-1214`）、Z.AI 最新系列价格（`GLM-5.4`）、Google Gemini 4 Standard 价格、目录与弃用日程（`Gemini Live 1`、`Gemini Live Duplex 1`、`Gemini Decision 2`、`Gemini Decision 1`、`Gemini Transcribe 1`、`Gemini Transcribe Live 1`、`Gemini Nano Banana 3`、`Gemini 4 Live`、`Gemini 4 Live Translate` 继续排除；2027-01-12 缓存写入计费预告不影响当前单价）、Moonshot AI / Kimi 内嵌 DocTable 各列与数据行及模型目录、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录。最新系列范围与排除项均无变化。美元兑人民币参考汇率仍为 6.6808（美联储 H.10 于 2026-12-14 发布，观测日期为 2026-12-11）。全部 17 个官方来源均首次抓取成功。

- 2026-12-19 复核了全部八家厂商。新增 Google Gemini Helium（`gemini-helium`），于 2026-12-18 发布为 Gemini 4 系列下的正式版（stable）模型，经官方 Gemini 价格页、模型目录、弃用日程及模型详情页确认：Standard 付费档位缓存命中／输入／输出（含 thinking tokens）单价为 USD 0.075/1.50/7.50 / 1M tokens，统一 1,048,576 tokens 上下文窗口（与输出共享，默认最大输出 65,536，最高 1,048,576），支持 5 档可配置思考级别与默认自动视频处理，仅支持隐式缓存（不支持显式缓存；Batch、Flex、Priority 与工具费用另计并排除）。既有 `Gemini 4 Hydrogen`（`gemini-4-hydrogen`）与 `Gemini 4 Carbon`、`Gemini 4 Neon` 均保持活跃且未弃用。价格表更新为覆盖 41 款模型、59 条计费记录，各列倍率基准不变。其余厂商与模型均无其他符合收录条件的新模型、已收录模型弃用或缓存命中、输入和输出 token 单价变化：OpenAI 新增的全双工语音／视频模型 `GPT-Live-1.2`（`gpt-live-1.2`）按会话时长每秒计费（音频 USD 0.05／分钟、音视频 USD 0.07／分钟、待机 USD 0.02／分钟），无可比 token 单价，与纯图像模型 `GPT-Image-2.6 Sunburst`/`Flare` 及官方目录中无独立条目的 Healthcare/Legal 配置一同排除，弃用表未变；Anthropic/Claude 仅将缓存读取倍率汇总行的措辞由 `0.1x base input price on most models` 调整为 `0.025x to 0.1x base input price`（与既有分模型表一致）并更新少量正文与导航，模型目录表未变；DeepSeek（`DeepSeek-V4.1-Flash-1214` 峰谷单价未变）；Z.AI（`GLM-5.4` 最新系列价格表未变）；Google Gemini 4（`Gemini Live 1`、`Gemini Live Duplex 1`、`Gemini Decision 2`、`Gemini Decision 1`、`Gemini Transcribe 1`、`Gemini Transcribe Live 1`、`Gemini Nano Banana 3`、`Gemini 4 Live`、`Gemini 4 Live Translate` 继续排除，2027-01-12 缓存写入计费预告及旧版 `gemini-2.5-*` 弃用页更新不影响当前 Gemini 4 单价）；Moonshot AI / Kimi（内嵌 DocTable 各列与数据行及模型目录未变）；小米 MiMo（海外实时价格未变，经规范入口 `https://mimo.mi.com/docs/en-US/price/pay-as-you-go` 首次直连抓取成功，仅页脚备案信息变更）；xAI（美国区域端点 Base URL 由 `us.api.x.ai/v1` 更新为 `us.api.grok.com/v1`，页面更新日期改为 2026-12-17，单价未变）。美元兑人民币参考汇率仍为 6.6808（美联储 H.10 于 2026-12-14 发布，观测日期为 2026-12-11）。全部 18 个官方来源（含 `gemini-helium` 模型详情页）中有 17 个首次抓取成功；`zai-pricing`（`https://docs.z.ai/guides/overview/pricing`）在第 1、2 次抓取时出现读取超时，经有界重试在第 3 次成功。因存在新增模型及已恢复的抓取超时，本次不自动 settle。

- 2026-12-18 复核了全部八家厂商。价格表仍覆盖 40 款模型、58 条计费记录，未发现符合收录条件的新模型、已收录模型弃用或缓存命中、输入和输出 token 单价变化。已核对 OpenAI Standard 长短上下文表、模型目录与弃用日程（价格页仅明确 272K 短上下文阈值包含缓存输入且超出后全部输入与输出均适用长上下文费率，弃用页将 2026-12-15 下线的自助微调 API 与面板移至已关闭表，目录未变；纯图像模型 `GPT-Image-2.6 Sunburst`/`GPT-Image-2.6 Flare` 及官方目录中无独立条目的 Healthcare/Legal 配置继续排除）、Claude 全球价格与目录（仅文档站导航与布局改版，全部表格文本未变）、DeepSeek 峰谷价格（`DeepSeek-V4.1-Flash-1214`）、Z.AI 最新系列价格（`GLM-5.4`）、Gemini 4 Standard 价格、目录与弃用日程（新发布的实时对话音视频 Live API 模型 `Gemini Live 1`（`gemini-live-1`，仅支持 Live Interactions API／`BidiGenerateContent`，不属于 Gemini 4 系列）与 `Gemini Live Duplex 1`（`gemini-live-duplex-1`，`v1beta`，按会话时长每秒计费另加 thinking tokens），与 `Gemini Decision 2`、`Gemini Decision 1`、`Gemini Transcribe 1`、`Gemini Transcribe Live 1`、`Gemini Nano Banana 3`、`Gemini 4 Live`、`Gemini 4 Live Translate` 一同排除；2027-01-12 缓存写入计费预告不影响当前单价）、Kimi 内嵌 DocTable 各列与数据行及模型目录、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录（文档重定向至 `docs.grok.com`，全球端点 Base URL 由 `api.x.ai/v1` 更新为 `api.grok.com/v1`，页面更新日期改为 2026-12-16，单价未变）。最新系列范围与排除项均无变化。美元兑人民币参考汇率仍为 6.6808（美联储 H.10 于 2026-12-14 发布，观测日期为 2026-12-11）。17 个官方来源中有 16 个首次抓取即取得完整内容；小米 MiMo 经旧入口 `platform.xiaomimimo.com/docs/en-US/price/pay-as-you-go` 抓取时重定向至 `mimo.mi.com/platform/docs/en-US/price/pay-as-you-go`，仅返回客户端 SPA 空壳（8,979 字节，无价格表），改用直连入口 `https://mimo.mi.com/docs/en-US/price/pay-as-you-go` 单源复抓一次成功（123,275 字节，与 2026-12-17 快照一致）。已将小米 MiMo 规范入口更新固化至 `skills/model-price-compare/references/official-sources.md` 与 `reliable-updates.md`，并在 `scripts/inspect_sources.py` 中新增 `is_empty_spa_shell` 空壳告警与回归测试。因发生过已恢复的 SPA 空壳抓取问题，本次不自动 settle。

- 2026-12-17 复核了全部八家厂商。价格表仍覆盖 40 款模型、58 条计费记录，未发现符合收录条件的新模型、已收录模型弃用或缓存命中、输入和输出 token 单价变化。已核对 OpenAI Standard 长短上下文表、模型目录与弃用日程（价格与目录未变，弃用页仅新增侧边栏项；纯图像模型 `GPT-Image-2.6 Sunburst`/`GPT-Image-2.6 Flare` 及官方目录中无独立条目的 Healthcare/Legal 配置继续排除）、Claude 全球价格与目录（全部表格文本未变）、DeepSeek 峰谷价格（`DeepSeek-V4.1-Flash-1214`）、Z.AI 最新系列价格（`GLM-5.4`）、Gemini 4 Standard 价格、目录与弃用日程（新发布的 Decisions API 模型 `Gemini Decision 2`（`gemini-decision-2`）无输出与缓存命中 token 定价，与 `Gemini Decision 1`、`Gemini Transcribe 1`、`Gemini Transcribe Live 1`、`Gemini Nano Banana 3`、已弃用的 `Gemini 4 Argon`、`Gemini 4 Live`、`Gemini 4 Live Translate` 一同排除；已排除的 `Gemini 4 Argon` 在 2026-12-15 停用后已从价格与活跃模型表移除，且邀请制 Contributor 档位表格更新不影响 Standard 单价；2027-01-12 缓存写入计费预告不影响当前单价）、Kimi 内嵌 DocTable 各列与数据行及模型目录、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录。最新系列范围与排除项均无变化。美元兑人民币参考汇率仍为 6.6808（美联储 H.10 于 2026-12-14 发布，观测日期为 2026-12-11）。全部 17 个官方来源均首次抓取成功。

- 2026-12-16 复核了全部八家厂商。价格表仍覆盖 40 款模型、58 条计费记录，未发现符合收录条件的新模型、已收录模型弃用或缓存命中、输入和输出 token 单价变化。已核对 OpenAI Standard 长短上下文表、模型目录与弃用日程（仅更新短／长上下文提示措辞与 2026-12-15 起停止提交自助微调作业说明，并将已下线的 GPT-5/o3 系列移至已关闭表；纯图像模型 `GPT-Image-2.6 Sunburst`/`GPT-Image-2.6 Flare` 及官方目录中无独立条目的 Healthcare/Legal 配置继续排除）、Claude 全球价格与目录（全部表格文本未变）、DeepSeek 峰谷价格（`DeepSeek-V4.1-Flash-1214`）、Z.AI 最新系列价格（`GLM-5.4`）、Gemini 4 Standard 价格、目录与弃用日程（仅内嵌表格标记排版调整，模型与单价未变；`Gemini Transcribe 1`、`Gemini Transcribe Live 1`、`Gemini Nano Banana 3`、已弃用的 `Gemini 4 Argon`、`Gemini 4 Live`、`Gemini 4 Live Translate` 与 `Gemini Decision 1` 继续排除，2027-01-12 缓存写入计费预告不影响当前单价）、Kimi 内嵌 DocTable 各列与数据行及模型目录、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录。最新系列范围与排除项均无变化。美元兑人民币参考汇率更新为 6.6808（美联储 H.10 于 2026-12-14 发布，观测日期为 2026-12-11），并重算人民币约价。全部 17 个官方来源均首次抓取成功。

- 2026-12-15 复核了全部八家厂商。价格表仍覆盖 40 款模型、58 条计费记录，未发现符合收录条件的新模型、已收录模型弃用或缓存命中、输入和输出 token 单价变化。DeepSeek 将 `DeepSeek V4.1 Flash`（`deepseek-flash`）的底层服务快照由 `DeepSeek-V4.1-Flash-1017` 更新为 `DeepSeek-V4.1-Flash-1214`，峰谷单价不变，已同步更新 CSV 及常设说明中的快照版本。已核对 OpenAI Standard 长短上下文表、模型目录与弃用日程（仅新增章节锚点、调整已排除音频转写表排版及导航／评测说明措辞；纯图像模型 `GPT-Image-2.6 Sunburst`/`GPT-Image-2.6 Flare` 及官方目录中无独立条目的 Healthcare/Legal 配置继续排除）、Claude 全球价格与目录（仅 HTML 属性与构建哈希变化，全部表格文本未变）、Z.AI 最新系列价格（`GLM-5.4`）、Gemini 4 Standard 价格、目录与弃用日程（`Gemini Transcribe 1`、`Gemini Transcribe Live 1`、`Gemini Nano Banana 3`、已弃用的 `Gemini 4 Argon`、`Gemini 4 Live`、`Gemini 4 Live Translate` 与 `Gemini Decision 1` 继续排除，2027-01-12 缓存写入计费预告不影响当前单价）、Kimi 内嵌 DocTable 各列与数据行及模型目录（仅在正文补充非流式请求 900 秒超时说明，价格表未变）、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录。最新系列范围与排除项均无变化。美元兑人民币参考汇率仍为 6.6701（美联储 H.10 于 2026-12-07 发布，观测日期为 2026-12-04）。17 个官方来源中有 16 个首次抓取成功；`zai-glm54`（`https://docs.z.ai/guides/llm/glm-5.4`）首次抓取出现读取超时，经有界重试在第 2 次成功。此外本地临时差异检查脚本在核对 HTML 表格文本与 Kimi DocTable 变动时曾因导入不存在函数名触发 `ImportError`；已在 `scripts/inspect_sources.py` 中固化并导出 `extract_html_tables`、`extract_html_table_texts` 与 `extract_kimi_doctables`，使检查阶段直接区分表格文本变动并精确提取 DocTable，同时补充回归测试与流程文档。因发生过已恢复的抓取超时与本地脚本错误，本次不自动 settle。

- 2026-12-14 复核了全部八家厂商。价格表仍覆盖 40 款模型、58 条计费记录，未发现符合收录条件的新模型、已收录模型弃用或缓存命中、输入和输出 token 单价变化。已核对 OpenAI Standard 长短上下文表、模型目录与弃用日程（仅在已排除的 GPT-Live 下新增语音成本估算链接；纯图像模型 `GPT-Image-2.6 Sunburst`/`GPT-Image-2.6 Flare` 及官方目录中无独立条目的 Healthcare/Legal 配置继续排除）、Claude 全球价格与目录、DeepSeek 峰谷价格、Z.AI 最新系列价格（`GLM-5.4`）、Gemini 4 Standard 价格、目录与弃用日程（`Gemini Transcribe 1`、`Gemini Transcribe Live 1`、`Gemini Nano Banana 3`、已弃用的 `Gemini 4 Argon`、`Gemini 4 Live`、`Gemini 4 Live Translate` 与 `Gemini Decision 1` 继续排除，2027-01-12 缓存写入计费预告不影响当前单价）、Kimi 内嵌 DocTable 各列与数据行及模型目录、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录。最新系列范围与排除项均无变化。美元兑人民币参考汇率仍为 6.6701（美联储 H.10 于 2026-12-07 发布，观测日期为 2026-12-04）。全部 17 个官方来源均首次抓取成功。推送后校验 GitHub Pages 时，因 `pages build and deployment` 耗时约 3 分钟、超出默认 12×10 秒轮询窗口（约 2 分钟）导致首次检查在 `in_progress` 状态超时，复查确认该次部署成功；已将 `scripts/check_pages.py` 默认有界轮询预算放宽至 24×10 秒（约 4 分钟），并补充回归测试与流程文档。因发生过已恢复的校验超时错误，本次不自动 settle。

- 2026-12-13（北京时间 03:00）再次复核了全部八家厂商。价格表仍覆盖 40 款模型、58 条计费记录，较 2026-12-13 稍早更新无新增符合收录条件的模型、已收录模型弃用或缓存命中、输入和输出 token 单价变化。已核对 OpenAI Standard 长短上下文表、模型目录与弃用日程（含 GPT-6.3 Astra；纯图像模型 `GPT-Image-2.6 Sunburst`/`GPT-Image-2.6 Flare` 及官方目录中无独立条目的 Healthcare/Legal 配置继续排除）、Claude 全球价格与目录、DeepSeek 峰谷价格、Z.AI 最新系列价格（`GLM-5.4`）、Gemini 4 Standard 价格、目录与弃用日程（`Gemini Transcribe 1`、`Gemini Transcribe Live 1`、`Gemini Nano Banana 3`、已弃用的 `Gemini 4 Argon`、`Gemini 4 Live`、`Gemini 4 Live Translate` 与 `Gemini Decision 1` 继续排除，2027-01-12 缓存写入计费预告不影响当前单价）、Kimi 内嵌 DocTable 各列与数据行及模型目录、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录。最新系列范围与排除项均无变化。美元兑人民币参考汇率仍为 6.6701（美联储 H.10 于 2026-12-07 发布，观测日期为 2026-12-04）。全部 17 个官方来源均首次抓取成功。本地在 PowerShell 中查找历史快照目录时，因命令模式下 `Test-Path ... -or ...` 未加括号触发参数解析错误；已在 `scripts/inspect_sources.py` 中新增 `--list-previous PARENT_DIR` 选项与回归测试，并更新可靠更新流程文档。因发生过已恢复的本地错误，本次不自动 settle。

- 2026-12-13 复核了全部八家厂商。新增 OpenAI GPT-6.3 Astra（`gpt-6.3-astra`），经官方价格表、模型目录及模型详情页确认：Standard 短上下文（≤272K 输入 tokens）缓存命中／输入／输出单价为 USD 0.40/8/40 / 1M tokens，长上下文（>272K 输入 tokens）为 USD 0.80/16/60 / 1M tokens，上下文窗口 1,050,000 tokens（最大输入 922,000、最大输出 128,000）。OpenAI 同批新增的纯图像模型 `GPT-Image-2.6 Sunburst` 与 `GPT-Image-2.6 Flare`，以及在官方目录中无独立条目的医疗配置 `gpt-6.3-astra-healthcare`，均与原有 Healthcare/Legal 配置一同排除。价格表更新为覆盖 40 款模型、58 条计费记录，各列倍率基准不变。OpenAI 既有模型及 Anthropic/Claude、DeepSeek、Z.AI（`GLM-5.4`）、Google Gemini 4（新增 2027-01-12 生效的缓存写入计费预告不影响当前 token 单价；`Gemini Transcribe 1`、`Gemini Transcribe Live 1`、`Gemini Nano Banana 3`、已弃用的 `Gemini 4 Argon`、`Gemini 4 Live`、`Gemini 4 Live Translate` 与 `Gemini Decision 1` 继续排除）、Moonshot AI / Kimi（内嵌 DocTable 各列与数据行及模型目录）、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录均无其他符合收录条件的新模型、已收录模型弃用或缓存命中、输入和输出 token 单价变化。美元兑人民币参考汇率仍为 6.6701（美联储 H.10 于 2026-12-07 发布，观测日期为 2026-12-04）。全部 18 个官方来源（含 `gpt-6.3-astra` 模型详情页）均首次抓取成功。因存在新增模型，本次不自动 settle。

- 2026-12-11 复核了全部八家厂商。价格表仍覆盖 39 款模型、56 条计费记录，未发现符合收录条件的新模型、已收录模型弃用或缓存命中、输入和输出 token 单价变化。已核对 OpenAI Standard 长短上下文表、模型目录与弃用日程（Healthcare 与 Legal 配置在官方目录中仍无独立条目继续排除）、Claude 全球价格与目录、DeepSeek 峰谷价格、Z.AI 最新系列价格（`GLM-5.4`）、Gemini 4 Standard 价格、目录与弃用日程（新发布的音频转写模型 `Gemini Transcribe 1` 与 `Gemini Transcribe Live 1` 以及图像模型 `Gemini Nano Banana 3`、已弃用的 `Gemini 4 Argon`、`Gemini 4 Live`、`Gemini 4 Live Translate`、`Gemini Decision 1` 均排除）、Kimi 内嵌 DocTable 各列、数据行及模型目录、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录。最新系列范围与排除项均无变化。美元兑人民币参考汇率仍为 6.6701（美联储 H.10 于 2026-12-07 发布，观测日期为 2026-12-04）。全部 17 个官方来源均首次抓取成功。

- 2026-12-10 复核了全部八家厂商。价格表仍覆盖 39 款模型、56 条计费记录，未发现符合收录条件的新模型、已收录模型弃用或缓存命中、输入和输出 token 单价变化。已核对 OpenAI Standard 长短上下文表、模型目录与弃用日程（Healthcare 与 Legal 配置在官方目录中仍无独立条目继续排除）、Claude 全球价格与目录、DeepSeek 峰谷价格、Z.AI 最新系列价格（`GLM-5.4`）、Gemini 4 Standard 价格、目录与弃用日程（图像模型 `Gemini Nano Banana 3` 以及已弃用的 `Gemini 4 Argon`、`Gemini 4 Live`、`Gemini 4 Live Translate`、`Gemini Decision 1` 继续排除）、Kimi 内嵌 DocTable 各列、数据行及模型目录、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录。最新系列范围与排除项均无变化。美元兑人民币参考汇率仍为 6.6701（美联储 H.10 于 2026-12-07 发布，观测日期为 2026-12-04）。全部 17 个官方来源均首次抓取成功。

- 2026-12-09 复核了全部八家厂商。价格表仍覆盖 39 款模型、56 条计费记录，未发现符合收录条件的新模型、已收录模型弃用或缓存命中、输入和输出 token 单价变化。已核对 OpenAI Standard 长短上下文表、模型目录与弃用日程（Healthcare 与 Legal 配置在官方目录中仍无独立条目继续排除）、Claude 全球价格与目录、DeepSeek 峰谷价格、Z.AI 最新系列价格（`GLM-5.4`）、Gemini 4 Standard 价格、目录与弃用日程（新发布的图像模型 `Gemini Nano Banana 3` 以及已弃用的 `Gemini 4 Argon`、`Gemini 4 Live`、`Gemini 4 Live Translate`、`Gemini Decision 1` 均排除）、Kimi 内嵌 DocTable 各列、数据行及模型目录、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录。最新系列范围与排除项均无变化。美元兑人民币参考汇率更新为 6.6701（美联储 H.10 于 2026-12-07 发布，观测日期为 2026-12-04），并重算人民币约价。全部 17 个官方来源均首次抓取成功。

- 2026-12-08 复核了全部八家厂商。价格表仍覆盖 39 款模型、56 条计费记录，未发现符合收录条件的新模型、已收录模型弃用或缓存命中、输入和输出 token 单价变化。已核对 OpenAI Standard 长短上下文表、模型目录与弃用日程（Healthcare 与 Legal 配置在官方目录中仍无独立条目继续排除）、Claude 全球价格与目录、DeepSeek 峰谷价格、Z.AI 最新系列价格（`GLM-5.4`）、Gemini 4 Standard 价格、目录与弃用日程（已弃用的 `Gemini 4 Argon` 及 `Gemini 4 Live`、`Gemini 4 Live Translate`、`Gemini Decision 1` 继续排除）、Kimi 内嵌 DocTable 各列、数据行及模型目录、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录。最新系列范围与排除项均无变化。美元兑人民币参考汇率仍为 6.6542（美联储 H.10 于 2026-11-30 发布，观测日期为 2026-11-27）。全部 17 个官方来源均首次抓取成功。本地运行 `inspect_sources.py` 时，因 Windows PowerShell 5.1 的 `>` 将输出重定向至来源目录内并默认写入 UTF-16LE BOM，导致 `*.txt` 扫描触发 UTF-8 解码失败；已在 `scripts/inspect_sources.py` 中固化 `--output PATH`（直接写入 UTF-8 并跳过自身）、直接 stdout 文件重定向自排除及更清晰的解码错误提示，同时补充回归测试并更新流程文档。因发生过已恢复的本地错误，本次不自动 settle。

- 2026-12-07 复核了全部八家厂商。价格表仍覆盖 39 款模型、56 条计费记录，未发现符合收录条件的新模型、已收录模型弃用或缓存命中、输入和输出 token 单价变化。已核对 OpenAI Standard 长短上下文表、模型目录与弃用日程（Healthcare 与 Legal 配置在官方目录中仍无独立条目继续排除，新增的 Private Inference 加价说明与已排除 Cyber 模型缓存写入价不影响标准费率）、Claude 全球价格与目录（仅控制台账单链接与措辞微调）、DeepSeek 峰谷价格、Z.AI 最新系列价格（`GLM-5.4`）、Gemini 4 Standard 价格、目录与弃用日程（已弃用的 `Gemini 4 Argon` 及 `Gemini 4 Live`、`Gemini 4 Live Translate`、`Gemini Decision 1` 继续排除）、Kimi 内嵌 DocTable 各列、数据行及模型目录（新增导航中的 Hosted Agents 定价不在 token 比较范围内）、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录。最新系列范围与排除项均无变化。美元兑人民币参考汇率仍为 6.6542（美联储 H.10 于 2026-11-30 发布，观测日期为 2026-11-27）。全部 17 个官方来源均首次抓取成功。

- 2026-12-06 复核了全部八家厂商。价格表仍覆盖 39 款模型、56 条计费记录，未发现符合收录条件的新模型、已收录模型弃用或缓存命中、输入和输出 token 单价变化。已核对 OpenAI Standard 长短上下文表、模型目录与弃用日程（Healthcare 与 Legal 配置在官方目录中仍无独立条目继续排除）、Claude 全球价格与目录、DeepSeek 峰谷价格、Z.AI 最新系列价格（`GLM-5.4`）、Gemini 4 Standard 价格、目录与弃用日程（已弃用的 `Gemini 4 Argon` 及 `Gemini 4 Live`、`Gemini 4 Live Translate`、`Gemini Decision 1` 继续排除）、Kimi 内嵌 DocTable 各列与数据行、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录。最新系列范围与排除项均无变化。美元兑人民币参考汇率仍为 6.6542（美联储 H.10 于 2026-11-30 发布，观测日期为 2026-11-27）。全部 17 个官方来源均首次抓取成功。

- 2026-12-05 复核了全部八家厂商。价格表仍覆盖 39 款模型、56 条计费记录，未发现符合收录条件的新模型、已收录模型弃用或缓存命中、输入和输出 token 单价变化。已核对 OpenAI Standard 长短上下文表、模型目录与弃用日程（Healthcare 与 Legal 配置在官方目录中仍无独立条目继续排除）、Claude 全球价格与目录、DeepSeek 峰谷价格、Z.AI 最新系列价格（`GLM-5.4`）、Gemini 4 Standard 价格、目录与弃用日程（已弃用的 `Gemini 4 Argon` 及 `Gemini 4 Live`、`Gemini 4 Live Translate`、`Gemini Decision 1` 继续排除）、Kimi 内嵌 DocTable 各列与数据行、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录。最新系列范围与排除项均无变化。美元兑人民币参考汇率仍为 6.6542（美联储 H.10 于 2026-11-30 发布，观测日期为 2026-11-27）。全部 17 个官方来源均首次抓取成功。

- 2026-12-04 复核了全部八家厂商。按已废弃模型排除规则移除已弃用的 Gemini 4 Argon（`gemini-4-argon`）：Google 已在官方 Gemini 价格、模型目录和弃用日程页面将其标为已弃用，自 2026-12-15 起将不再支持在 Google AI Studio 中选用，且 API 请求将自动路由至 Gemini 4 Carbon（`gemini-4-carbon`）并按 Carbon 同价计费。其余已收录模型的缓存命中、输入和输出 token 单价均无变化，也未发现符合收录条件的新模型。已核对 OpenAI Standard 长短上下文表与模型目录（Healthcare 与 Legal 配置在官方目录中仍无独立条目继续排除）、Claude 全球价格与目录、DeepSeek 峰谷价格、Z.AI 最新系列价格（`GLM-5.4`）、Gemini 4 Standard 价格、目录与弃用日程（`Gemini 4 Live`、`Gemini 4 Live Translate` 与 `Gemini Decision 1` 继续排除）、Kimi 内嵌 DocTable 各列与数据行、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录。价格表更新为覆盖 39 款模型、56 条计费记录，各列倍率基准不变。美元兑人民币参考汇率仍为 6.6542（美联储 H.10 于 2026-11-30 发布，观测日期为 2026-11-27）。全部 15 个官方来源（含 Gemini 弃用日程）均首次抓取成功。因存在模型清单移除变更，本次不自动 settle。

- 2026-12-03 复核了全部八家厂商，本次有多项价格与系列变更：（1）Z.AI 正式开放 GLM-5.4（`glm-5.4`，1M 上下文、128K 最大输出）的 Model API 及定价，每百万 tokens 缓存命中／输入／输出为 USD 0.26/1.4/4.4（缓存存储限时免费）；已新增 GLM-5.4，并按最新系列规则同步移除原 GLM-5.3 系列（`GLM-5.3`、`GLM-5.3-Flash`、`GLM-5.3-FlashX`、`GLM-5.3-FlashX-Legal`）。（2）OpenAI 的 GPT-5.6 Sol 促销价于 2026-11-30 后结束，Standard 缓存命中／输入／输出单价调整为短上下文 USD 0.50/5/30、长上下文 USD 1/10/45 / 1M tokens；OpenAI 另将已退役图像模型 GPT Image 1.5/1-mini/chatgpt-image-latest 标记下线并将 GPT-Live-1/GPT-Realtime-2 标记弃用（均在范围之外），Healthcare 与 Legal 配置在官方目录中仍无独立条目继续排除。（3）Google 的 Gemini 4 Argon 与 Gemini 4 Carbon 自 2026-12-01 起结束首发优惠，Standard 付费缓存命中／输入／输出单价调整为 USD 0.20/4/20 / 1M tokens；新列出的 Gemini 4 Live（`gemini-4-live`）与 Gemini 4 Live Translate（`gemini-4-live-translate`）为实时语音／Live 模型且无缓存命中 token 定价，与 Gemini Decision 1 一同排除。已核对 Claude 全球价格与目录（仅移除已弃用的 Opus 4.8 Fast mode、标记 Sonnet 4.5 弃用及 Bedrock Managed Agents／账单 FAQ 措辞调整）、DeepSeek 峰谷价格、Kimi 内嵌 DocTable 各列与数据行、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录（仅侧边栏文档链接更新）。价格表更新为覆盖 40 款模型、57 条计费记录，各列倍率基准不变。美元兑人民币参考汇率更新为 6.6542（美联储 H.10 于 2026-11-30 发布，观测日期为 2026-11-27），并重算人民币约价。全部 14 个官方来源均首次抓取成功。推送后校验 GitHub Pages 时，GitHub API 的 `/actions/runs?head_sha=` 过滤对 `dynamic` Pages 运行返回空列表导致超时；已将 `scripts/check_pages.py` 修复为优先查询最近运行（`/actions/runs?per_page=20`）并在本地精确匹配 `head_sha`（超出最近 20 条时再回退 `?head_sha=`），同时补充回归测试并更新流程文档。因存在新增模型、token 单价变动及已恢复的校验错误，本次不自动 settle。

- 2026-12-01（北京时间 03:00，UTC 及太平洋时间仍为 2026-11-30）复核了全部八家厂商。价格表仍覆盖 43 款模型、60 条计费记录，未发现符合收录条件的新模型，缓存命中、输入和输出 token 单价均无变化。已核对 OpenAI Standard 长短上下文表与模型目录（Healthcare 与 Legal 模型配置在官方模型目录中仍无独立条目，继续排除）、Claude 全球价格与目录（仅排除项 Fast mode 的措辞与排版微调）、DeepSeek 峰谷价格、Z.AI 最新系列价格（GLM-5.4 仍仅面向 GLM Coding Plan 开放且未公布 API token 定价）、Gemini 4 Standard 价格与目录（Gemini Decision 1 不适用输出及缓存命中 token 定价，继续排除）、Kimi 内嵌 DocTable 各列与数据行、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录（仅侧边栏导航、标题大小写及 Grok API/Console 品牌措辞更新）。最新系列范围、排除项及促销期限（含 GPT-5.6 Sol、Gemini 4 Argon 与 Carbon 截至 2026-11-30 的优惠，核验时按 UTC/太平洋时间仍在有效期内）均无变化。美元兑人民币参考汇率仍为 6.6770（美联储 H.10 于 2026-11-23 发布，观测日期为 2026-11-20）。全部 14 个官方来源均首次抓取成功。

- 2026-11-30 复核了全部八家厂商。价格表仍覆盖 43 款模型、60 条计费记录，未发现符合收录条件的新模型，缓存命中、输入和输出 token 单价均无变化。已核对 OpenAI Standard 长短上下文表与模型目录（Healthcare 与 Legal 模型配置在官方模型目录中仍无独立条目，继续排除）、Claude 全球价格与目录、DeepSeek 峰谷价格、Z.AI 最新系列价格（GLM-5.4 仍仅面向 GLM Coding Plan 开放且未公布 API token 定价）、Gemini 4 Standard 价格与目录（Gemini Decision 1 不适用输出及缓存命中 token 定价，继续排除）、Kimi 内嵌 DocTable 各列与数据行、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录。最新系列范围、排除项及促销期限（含 GPT-5.6 Sol、Gemini 4 Argon 与 Carbon 截至 2026-11-30 的优惠）均无变化。美元兑人民币参考汇率仍为 6.6770（美联储 H.10 于 2026-11-23 发布，观测日期为 2026-11-20）。全部 14 个官方来源均首次抓取成功。

- 2026-11-29 复核了全部八家厂商。价格表仍覆盖 43 款模型、60 条计费记录，未发现符合收录条件的新模型，缓存命中、输入和输出 token 单价均无变化。已核对 OpenAI Standard 长短上下文表与模型目录（Healthcare 与 Legal 模型配置在官方模型目录中仍无独立条目，继续排除）、Claude 全球价格与目录、DeepSeek 峰谷价格、Z.AI 最新系列价格（GLM-5.4 仍仅面向 GLM Coding Plan 开放且未公布 API token 定价）、Gemini 4 Standard 价格与目录（Gemini Decision 1 不适用输出及缓存命中 token 定价，继续排除）、Kimi 内嵌 DocTable 各列与数据行、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录。最新系列范围、排除项及促销期限（含 GPT-5.6 Sol、Gemini 4 Argon 与 Carbon 截至 2026-11-30 的优惠）均无变化。美元兑人民币参考汇率仍为 6.6770（美联储 H.10 于 2026-11-23 发布，观测日期为 2026-11-20）。全部 14 个官方来源均首次抓取成功。

- 2026-11-28 复核了全部八家厂商。价格表仍覆盖 43 款模型、60 条计费记录，未发现符合收录条件的新模型，缓存命中、输入和输出 token 单价均无变化。已核对 OpenAI Standard 长短上下文表与模型目录（Healthcare 与 Legal 模型配置在官方模型目录中仍无独立条目，继续排除）、Claude 全球价格与目录、DeepSeek 峰谷价格、Z.AI 最新系列价格（GLM-5.4 仍仅面向 GLM Coding Plan 开放且未公布 API token 定价）、Gemini 4 Standard 价格与目录（Gemini Decision 1 不适用输出及缓存命中 token 定价，继续排除）、Kimi 内嵌 DocTable 各列与数据行、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录（仅调整已排除的 Grok 4.7 Fast 与美国区域说明中的 `< 200k` / `≥ 200k` 阈值措辞，以及图片输入规格文档）。最新系列范围、排除项及促销期限（含 GPT-5.6 Sol、Gemini 4 Argon 与 Carbon 截至 2026-11-30 的优惠）均无变化。美元兑人民币参考汇率仍为 6.6770（美联储 H.10 于 2026-11-23 发布，观测日期为 2026-11-20）。全部 14 个官方来源均首次抓取成功。本地使用 `&&` 串联更新、构建与校验命令时在 Windows PowerShell 5.1 下触发语法错误；已为 `scripts/update_verification.py` 固化 `--build-and-validate` 选项与回归测试，并在 `AGENTS.md` 和可靠更新流程中补充 PowerShell 5.1 命令串联规范。因发生过已恢复的本地错误，本次不自动 settle。

- 2026-11-27 复核了全部八家厂商。价格表仍覆盖 43 款模型、60 条计费记录，未发现符合收录条件的新模型，缓存命中、输入和输出 token 单价均无变化。已核对 OpenAI Standard 长短上下文表与模型目录（Healthcare 与 Legal 模型配置在官方模型目录中仍无独立条目，继续排除）、Claude 全球价格与目录（仅少量非定价措辞与货币标注调整）、DeepSeek 峰谷价格、Z.AI 最新系列价格（GLM-5.4 仍仅面向 GLM Coding Plan 开放且未公布 API token 定价）、Gemini 4 Standard 价格与目录（仅更新 Gemma 4 模型卡链接；Gemini Decision 1 不适用输出及缓存命中 token 定价，继续排除）、Kimi 内嵌 DocTable 各列与数据行、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录（新增 `grok-4.6-latest` 与 `grok-4.7-latest` 别名，按规则不重复计入）。最新系列范围、排除项及促销期限（含 GPT-5.6 Sol、Gemini 4 Argon 与 Carbon 截至 2026-11-30 的优惠）均无变化。美元兑人民币参考汇率仍为 6.6770（美联储 H.10 于 2026-11-23 发布，观测日期为 2026-11-20）。全部 14 个官方来源均首次抓取成功。

- 2026-11-26 复核了全部八家厂商。价格表仍覆盖 43 款模型、60 条计费记录，未发现符合收录条件的新模型，缓存命中、输入和输出 token 单价均无变化。已核对 OpenAI Standard 长短上下文表与模型目录（Healthcare 与 Legal 模型配置在官方模型目录中仍无独立条目，继续排除）、Claude 全球价格与目录、DeepSeek 峰谷价格、Z.AI 最新系列价格（GLM-5.4 仍仅面向 GLM Coding Plan 开放且未公布 API token 定价）、Gemini 4 Standard 价格与目录（Gemini Decision 1 不适用输出及缓存命中 token 定价，继续排除）、Kimi 内嵌 DocTable 各列与数据行、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录。最新系列范围、排除项及促销期限（含 GPT-5.6 Sol、Gemini 4 Argon 与 Carbon 截至 2026-11-30 的优惠）均无变化。美元兑人民币参考汇率仍为 6.6770（美联储 H.10 于 2026-11-23 发布，观测日期为 2026-11-20）。全部 14 个官方来源均首次抓取成功。

- 2026-11-25 复核了全部八家厂商。价格表仍覆盖 43 款模型、60 条计费记录，未发现符合收录条件的新模型，缓存命中、输入和输出 token 单价均无变化。已核对 OpenAI Standard 长短上下文表与模型目录（新增 Healthcare 模型配置在官方模型目录中无独立条目，与 Legal 配置同样排除）、Claude 全球价格与目录、DeepSeek 峰谷价格、Z.AI 最新系列价格（GLM-5.4 仍仅面向 GLM Coding Plan 开放且未公布 API token 定价）、Gemini 4 Standard 价格与目录（仅少量非定价脚注和措辞调整）、Kimi 内嵌 DocTable 各列与数据行、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录（xAI 移除了本就排除在外的 grok-build-0.1）。最新系列范围、排除项及促销期限（含 GPT-5.6 Sol、Gemini 4 Argon 与 Carbon 截至 2026-11-30 的优惠）均无变化。美元兑人民币参考汇率更新为 6.6770（美联储 H.10 于 2026-11-23 发布，观测日期为 2026-11-20），并重算人民币约价。全部 14 个官方来源均首次抓取成功。

- 2026-11-24 复核了全部八家厂商。价格表仍覆盖 43 款模型、60 条计费记录，未发现符合收录条件的新模型，缓存命中、输入和输出 token 单价均无变化。已核对 OpenAI Standard 长短上下文表与模型目录、Claude 全球价格与目录、DeepSeek 峰谷价格、Z.AI 最新系列价格、Gemini 4 Standard 价格与目录（仅新增非定价脚注及视频模型路由排版调整）、Kimi 内嵌 DocTable 各列与数据行、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录。Z.AI 模型文档新列出 GLM-5.4，但目前仅面向 GLM Coding Plan 开放，Model API 需待安全评估完成后上线且未公布 API token 定价，故暂不纳入，GLM-5.3 仍为当前已定价最新系列。最新系列范围、排除项及促销期限（含 GPT-5.6 Sol、Gemini 4 Argon 与 Carbon 截至 2026-11-30 的优惠）均无变化。美元兑人民币参考汇率仍为 6.6710（美联储 H.10 于 2026-11-16 发布，观测日期为 2026-11-13）。13 个官方来源中有 12 个首次抓取成功；Z.AI 在首次批量抓取及单源重试时均因首个 DNS A 记录（76.76.21.93）在 TLS 握手阶段返回 WinError 10054 断连而失败，另一 A 记录（76.76.21.241）正常响应；此外本地一次 PowerShell 内联解析命令也因引号解析报错。已在 scripts/fetch_official.py 中通过 FailoverHTTPSConnection 固化多 DNS 地址的 TCP/TLS 传输层故障转移（严格保留主机名与证书校验），并补充回归测试与流程说明，修复后 Z.AI 首次抓取即成功。因发生过已恢复错误，本次不自动 settle。

- 2026-11-23 复核了全部八家厂商。价格表仍覆盖 43 款模型、60 条计费记录，未发现符合收录条件的新模型，缓存命中、输入和输出 token 单价均无变化。已核对 OpenAI Standard 长短上下文表与模型目录、Claude 全球价格与目录、DeepSeek 峰谷价格、Z.AI 最新系列价格、Gemini 4 Standard 价格与目录、Kimi 内嵌 DocTable 各列与数据行、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录（xAI 移除了 Speech to Text 的 New 标记，不在比较范围内）。最新系列范围、排除项及促销期限（含 GPT-5.6 Sol、Gemini 4 Argon 与 Carbon 截至 2026-11-30 的优惠）均无变化。美元兑人民币参考汇率仍为 6.6710（美联储 H.10 于 2026-11-16 发布，观测日期为 2026-11-13）。13 个官方来源中有 12 个首次抓取成功；Z.AI 在首次批量抓取时连续三次遭遇远端断连（WinError 10054）失败，随后通过 `scripts/fetch_official.py` 单源有界复抓一次成功。已更新 `scripts/fetch_official.py` 发送 `Connection: close` 并覆盖响应读取阶段的 `ConnectionError`/`HTTPException` 断连重试，同时补充回归测试与流程说明。因发生过已恢复的抓取错误，本次不自动 settle。

- 2026-11-22 复核了全部八家厂商。价格表仍覆盖 43 款模型、60 条计费记录，未发现符合收录条件的新模型，缓存命中、输入和输出 token 单价均无变化。已核对 OpenAI Standard 长短上下文表与模型目录、Claude 全球价格与目录、DeepSeek 峰谷价格、Z.AI 最新系列价格、Gemini 4 Standard 价格与目录、Kimi 内嵌 DocTable 各列与数据行、小米 MiMo 海外实时价格，以及 xAI 全球上下文分层与目录。最新系列范围、排除项及促销期限（含 GPT-5.6 Sol、Gemini 4 Argon 与 Carbon 截至 2026-11-30 的优惠）均无变化。美元兑人民币参考汇率仍为 6.6710（美联储 H.10 于 2026-11-16 发布，观测日期为 2026-11-13）。本次全部官方来源均一次抓取成功。本地调用 `gh run list` 时因已安装的 GitHub CLI 未登录失败，已改用 GitHub 公开 REST API 完成 Pages 状态校验，并将公开 API 有界检查固化到 `scripts/check_pages.py`、回归测试及规则文档中。因发生过已恢复的本地错误，本次不自动 settle。

- 2026-11-21 复核了八家厂商。价格表仍覆盖 43 款模型、60 条计费记录，未发现符合收录条件的新模型，缓存命中、缓存未命中和输出 token 单价均无变化。OpenAI 新列出按分钟计费的语音模型 GPT-Live-1.1，并宣布逐步结束 Flex 测试。xAI 将 Grok Build 0.1 的标示上下文窗口从 256K 调高到 500K。这些项目均在比较范围之外。Gemini 4 Argon 和 Carbon 的 Standard 首发价格持续至 2026-11-30。美元兑人民币参考汇率仍为 6.6710（美联储 H.10 于 2026-11-16 发布，观测日期为 2026-11-13）。本次官方来源均一次抓取成功。

- 2026-11-20 重新核验全部八家厂商。新增收录稳定版 Gemini 4 Neon 和 Gemini 4 Hydrogen，Standard 缓存命中／输入／输出每百万 tokens 分别为 USD 0.15/3/15 和 USD 0.075/1.50/7.50。两款均支持 1,048,576 tokens 的统一上下文窗口和隐式缓存，long decode 的输出上限为 1,048,576 tokens。Google 本次新增 Neon；Hydrogen 的价格已出现在上次快照中，但来源检查脚本过滤了封装在 HTML 中的长篇 Markdown 正文。现已修复正文提取并加入回归测试。Genie 4 用于交互式视频生成且无缓存命中价格，未纳入。既有模型的 token 单价和倍率基准均未变化，现覆盖 43 个模型、60 行价格。美元兑人民币维持 6.6710（美联储 H.10 于 2026-11-16 发布，观测日期为 2026-11-13）。所有官方来源均在首次抓取时成功。

- 2026-11-19 重新核验全部八家厂商：没有新增符合条件的模型，也没有 token 价格变化，仍为 41 个模型、58 行价格。已核对 OpenAI Standard 价格及目录、Claude 全球价格及目录、DeepSeek 峰谷 token 价格、Z.AI 最新系列、Gemini Standard 价格及目录、Kimi 内嵌 DocTable 的列和数据行、小米海外价格与 xAI 全球上下文分层及目录。DeepSeek 现说明自北京时间 2026-11-18 12:00 起，模型触发的服务端搜索和网页抓取免费；直接调用 Search/Fetch API 仍各按每 1,000 次成功请求 USD 0.75 计费，属于本表排除项。小米移除了旧模型下线提示并更新页面日期，token 价格不变。最新系列范围、排除项及促销有效期均不变。美元兑人民币仍为 6.6710（美联储 H.10 于 2026-11-16 发布，观测日期为 2026-11-13）。全部官方来源均首次抓取成功，来源抓取没有错误。检查发现英文常设汇率说明滞后，已修正；scripts/validate_reports.py 现校验双语常设汇率及来源日期，并增加回归测试。本次报告错误导致不自动 settle。 本地说明修改脚本也因通用短语在历史段落中重复出现而触发断言失败，已恢复修改，并在可靠更新流程固化按日期限定完整段落的规则。

- 2026-11-18 重新核验全部八家厂商：新增 GPT-6.2 Astra 和 GPT-6.2 Sol，已通过官方目录、模型页和 Standard 价格表确认。每百万 tokens 的缓存命中／输入／输出美元价格，短上下文分别为 0.40/8/40 和 0.10/2/10；超过 272K 输入 tokens 时分别为 0.80/16/60 和 0.20/4/15，适用于完整请求。两者上下文均为 1,050,000，最大输入 922,000，最大输出 128,000 tokens。缓存写入、Batch、Fast、Ultrafast 和后台完成窗口折扣均排除。法律配置及受限 Rosalind 科研模型继续不纳入，包括其新公布的优惠价格。既有模型 token 价格和倍率基准不变，现共 41 个模型、58 行价格。已核对 Claude 全球价格与目录、DeepSeek 峰谷费率、Z.AI 最新系列、Gemini Standard 与目录、Kimi 内嵌 DocTable 列和数据行、MiMo 海外价格、xAI 全球上下文分层与目录。USD/CNY 更新为 6.6710（美联储 H.10 发布日期 2026-11-16，观测日期 2026-11-13）。所有官方来源均首次抓取成功。因新增模型，本次不自动 settle。

- 2026-11-17 重新核验全部八家厂商：没有符合收录条件的新模型或 token 价格变化，仍为 39 个模型、54 行价格。已核对 OpenAI Standard 完整表与目录、Claude 全球价格、DeepSeek 峰谷价格、Z.AI 最新系列、Gemini Standard、Kimi 内嵌 DocTable 各列与数据行、MiMo 海外价格及 xAI 全球上下文分层。适用的 HTML 价格表均未变化，最新系列范围、排除项和优惠期限不变。美元兑人民币仍为 6.6760（美联储 H.10 于 2026-11-09 发布，观测日期为 2026-11-06）。所有官方抓取均首次成功。本地读取历史汇率快照时因文件实际名为 fed 而非 fx 失败，已使用正确快照完成核验；scripts/inspect_sources.py 已固化来源名称映射、缺失快照提示和原始表格/内嵌片段比较，并增加回归测试。本次因发生过已恢复的本地错误，不自动 settle。

- 2026-11-16 重新核验全部八家厂商：未发现符合收录条件的新模型或 token 价格变化，仍为 39 个模型、54 行价格。已核对 OpenAI Standard 价格及模型目录、Claude 全球路由价格、DeepSeek 高峰与低峰价格、Z.AI 最新系列价格、Gemini Standard 价格、Kimi 内嵌表的输入/输出/缓存命中列及数据、MiMo 海外实时价格和 xAI 全球上下文分层价格。最新系列范围、排除项及优惠期限均未变化。USD/CNY 仍为 6.6760（美联储 H.10 发布于 2026-11-09，观测日期 2026-11-06）。全部官方来源均首次抓取成功。

- 2026-11-15 重新核验全部八家厂商：没有符合收录条件的新模型或 token 价格变化，仍覆盖 39 个模型、54 行价格。已核对 OpenAI Standard 价格及模型目录、Claude 全球价格、DeepSeek 高峰/低峰费率、Z.AI 最新系列价格、Gemini Standard 价格、Kimi 内嵌表格的输入/输出/缓存命中列及各行、MiMo 海外实时价格和 xAI 全球上下文分层。Claude 文档导航变化不影响价格。最新系列范围、排除项和促销有效期保持不变。USD/CNY 仍为 6.6760（美联储 H.10 于 2026-11-09 发布，观测日期为 2026-11-06）。全部官方抓取均首次成功。

- 2026-11-14 重新核验全部八家厂商：没有符合收录条件的新模型或 token 价格变化，仍覆盖 39 个模型、54 行价格。已核对 OpenAI Standard 价格及模型目录、Claude 全球价格、DeepSeek 高峰/低峰费率、Z.AI 最新系列价格、Gemini Standard 价格、Kimi 内嵌表格的输入/输出/缓存命中列及各行、MiMo 海外实时价格和 xAI 全球上下文分层。OpenAI 纯图像定价新增项、目录大小写调整、DeepSeek 搜索/文件/语音 API 费用及导航变化不影响本次 token 比较。最新系列范围、排除项和促销有效期保持不变。USD/CNY 仍为 6.6760（美联储 H.10 于 2026-11-09 发布，观测日期为 2026-11-06）。全部官方抓取均首次成功。

- 2026-11-13 重新核验全部八家厂商：未发现符合收录条件的新模型或 token 单价变化，仍覆盖 39 个模型、54 行价格。OpenAI Standard 价格及模型目录未变；已核对 Claude 全球价格、DeepSeek 高峰/低峰价格、Z.AI 最新系列价格、Gemini Standard 价格、Kimi 内嵌表格的输入/输出/缓存命中列及数据、MiMo 海外实时价格和 xAI 全球上下文分层价格。Claude 新增自托管 Managed Agents 联系销售说明，Kimi 移除旧 K2 导航链接，均不影响本比较。最新系列范围、排除项和优惠期限未变。美元兑人民币仍为 6.6760（美联储 H.10 于 2026-11-09 发布，观测日期 2026-11-06）。全部官方抓取均首次成功。

- 2026-11-12 重新核验全部八家厂商：没有符合收录条件的新模型或 token 价格变化，仍覆盖 39 个模型、54 行价格。已核对 OpenAI 完整 Standard 长短上下文表及模型目录、Claude 全球标准价格、DeepSeek 高峰与非高峰费率、Z.AI 最新系列价格、Gemini Standard 价格、Kimi 内嵌价格表的列与行、MiMo 海外实时费率及 xAI 全球上下文分层价格。Claude 文档措辞有所调整，适用费率未变。最新系列范围、排除项及促销有效期不变。USD/CNY 维持 6.6760（美联储 H.10 于 2026-11-09 发布，观测日期为 2026-11-06）。所有官方来源均首次抓取成功。

- 2026-11-11 重新核验全部八家厂商：新增稳定版 Gemini 4 Carbon（API ID：gemini-4-carbon），已通过官方模型目录和模型页确认。Standard 缓存命中／输入／输出价为每百万 tokens USD 0.10/2/10，有效至 2026-11-30；2026-12-01 起为 USD 0.20/4/20。统一上下文窗口为 1,048,576 tokens，默认最大输出 65,536 tokens，long decode 最高可达 1,048,576。仅支持隐式缓存；Batch、Flex、Priority 和工具费用排除。既有模型 token 价格及倍率基准不变，现共 39 个模型、54 行价格。已核对 OpenAI 完整 Standard 表、Claude 全球价格、DeepSeek 峰谷价格、Z.AI、Gemini Standard、Kimi 内嵌表列及数据、小米海外实时价格与 xAI 全球上下文分层。USD/CNY 更新为 6.6760（美联储 H.10 发布日期 2026-11-09，观测日期 2026-11-06）。全部官方抓取首次成功。本地校验发现同价行排序不一致；新增同步脚本随后补充 CRLF 支持，diff 检查也发现新增模型行混入 CRLF。均已修正，scripts/sync_report_tables.py 及回归检查已固化 CSV 顺序同步和报告换行保留。因新增模型及已恢复的本地错误，本次不自动 settle。

- 2026-11-10 重新核验全部八家厂商：新增 2026-11-09 发布的 Claude Fable 5.2 和 Claude Mythos 5.2（API ID：claude-fable-5-2、claude-mythos-5-2），Standard 缓存命中／输入／输出价格均为每 1M tokens USD 0.20/8/40。两者上下文均为 1M、最大输出均为 128K；Mythos 5.2 仅向通过 Anthropic 验证计划的组织开放。5 分钟／1 小时缓存写入价为每 1M tokens USD 10/16，不计入主表，Batch 和 fast mode 亦排除。既有 token 价格、倍率基准、最新系列范围和排除项不变；现共 38 个模型、53 行价格。已核对 OpenAI 完整 Standard 表和模型目录、Kimi 内嵌价格表列及数据。USD/CNY 仍为 6.6538（美联储 H.10 发布日期 2026-11-02，观测日期 2026-10-30）。全部官方抓取首次成功。本地一次内嵌解析命令因 PowerShell 引号处理失败；已将 HTML 检查和来源差异比较固化到 scripts/inspect_sources.py，并补充回归检查。本次不符合自动 settle 条件。

- 2026-11-09 已重新核验全部八家厂商：没有符合收录条件的新模型，token 价格无变化，仍覆盖 36 个模型、51 条价格记录。OpenAI Standard 长短上下文价格表及模型目录、Claude 全球价格、DeepSeek 峰谷价格、Z.AI、Gemini Standard 价格、Kimi 内嵌价格表的列和行、小米海外实时 API 价格及 xAI 全球上下文分层均确认现有价格。最新系列范围和排除项不变；图像和音频模型、受限科研模型、专项网络安全模型及渠道专属 Fast 版本继续排除。USD/CNY 仍为 6.6538（美联储 H.10 于 2026-11-02 发布，观测日期为 2026-10-30）。所有官方来源均首次抓取成功。本地 PowerShell 参数引号及 Windows rg 通配符路径曾导致错误；批量抓取已固化到 scripts/fetch_sources.py，增加 Unicode 和失败状态回归检查，可靠更新流程也已记录脚本文件执行及 rg glob 用法。本次不符合自动 settle 条件。

- 2026-11-08 重新核验全部八家厂商：没有新增符合条件的模型，也没有 token 价格变化，仍为 36 个模型、51 行价格。OpenAI Standard 长短上下文表、Claude 全球路由价格、DeepSeek 峰谷价、Z.AI、Gemini Standard 价格、Kimi 内嵌价格表各列及数据行、小米海外实时 API 价格和 xAI 全球端点上下文分层均确认现有价格。最新系列范围及排除项不变。美元兑人民币仍为 6.6538（美联储 H.10 于 2026-11-02 发布，观测日期为 2026-10-30）。全部官方来源均首次抓取成功。本地 PowerShell profile 执行、缺少 py/gh 命令及管道编码导致错误，已通过无 profile 执行、已安装的 Python、GitHub 公开 API 和直接写入 UTF-8 文件恢复流程。首次读取保护、可选工具检测与备用路径及中文文件写入规则已固化到 AGENTS.md 和可靠更新流程。本次不符合自动 settle 条件。

- 2026-11-07 重新核验全部八家厂商：没有符合条件的新模型或 token 价格变化，仍覆盖 36 个模型、51 条价格记录。OpenAI Standard 长短上下文表、Kimi 内嵌价格表列与行，以及 Gemini Standard 价格均确认现有费率。最新系列范围与排除规则不变；新增图像/音频模型及专用网络安全模型仍不纳入。USD/CNY 维持 6.6538（美联储 H.10 于 2026-11-02 发布，观测日期为 2026-10-30）。本次遇到本地 PowerShell profile/编码、Windows Python 占位命令、不受支持的 Markdown 响应、SSH 代理程序缺失及 Git 作者身份未配置错误；已通过核验的备用路径恢复来源读取和仓库连接，处理规则已固化到可靠更新流程，并为核验说明增加编码损坏检查。本次不符合自动 settle 条件。

- 2026-11-05 重新核验全部八家厂商：没有符合收录条件的新模型，token 单价没有变化，仍为 36 个模型、51 条价格记录。OpenAI Standard 长短上下文表及 Kimi 内嵌价格表的列和数据均确认现有费率。按官方价格页将 GPT-5.6 Sol 促销期限备注更新至 2026-11-30。最新系列范围和排除项不变。美元兑人民币维持 6.6538（美联储 H.10 于 2026-11-02 发布，观测日期为 2026-10-30）。所有来源读取均无错误。 本地空白校验首次将 CSV 的 CRLF 换行误报为行尾空白，已补充 CSV Git 属性并保留真正行尾空格检查。本次不自动 settle。

- 2026-11-04 重新核验全部八家厂商：未发现符合收录条件的新模型或 token 价格变化，仍覆盖 36 个模型、51 条价格记录。OpenAI Standard 长短上下文表及 Kimi 内嵌表格的列和数据均确认现有价格。最新系列范围及排除项不变。USD/CNY 更新为 `6.6538`（美联储 H.10 于 2026-11-02 发布，观测日期为 2026-10-30），并重新计算人民币约价。本次官方来源读取均无错误；本地空白校验首次将历史 CRLF 换行判为行尾空白，已通过 README 专用 Git 属性修复识别并保留真正行尾空格检查。本次不自动 settle。

- 2026-11-03 重新核验全部八家厂商：未发现符合收录条件的新模型或 token 价格变化，仍覆盖 36 个模型、51 条价格记录。OpenAI Standard 长短上下文表及 Kimi 内嵌表格的列和数据均确认现有价格。最新系列范围及排除项不变：受限 Rosalind 模型、Astra 法律配置、Gemini 3.8 及图像/音频/视频模型继续排除。USD/CNY 保持 `6.6702`（美联储 H.10 当前发布日为 2026-10-26，观测日为 2026-10-23）。本次全部来源读取和核验均无错误。

- 2026-11-02 重新核验全部八家厂商：现有模型 token 价格不变，仍覆盖 36 个模型、51 条价格行。OpenAI Standard 长短上下文完整表及 Kimi 内嵌表的列与数据均确认现有价格。未确认符合收录条件的新独立模型：gpt-6-rosalind 属于受限生命科学研究模型，gpt-6-astra-law 在定价页列为法律模型配置，官方模型目录未列出独立条目，两者均不纳入本报告。DeepSeek 自 11 月 1 日起的 Search/Fetch 计费及 OpenAI FedRAMP 加价属于排除的工具或区域费用。美元兑人民币仍为 `6.6702`（美联储 H.10 于 2026-10-26 发布，观测日期 2026-10-23）。按 ID 推测的法律配置详情 URL 返回 404，随后通过官方价格表及文档、模型索引完成核查；已在可靠更新流程固化链接发现规则，本次不自动 settle。

- 2026-10-31 重新核验全部八家厂商：未发现符合收录规则的新模型或 token 单价变化，仍覆盖 36 个模型、51 条价格记录。OpenAI Standard 长短上下文 Markdown 表格及 Kimi 页面内嵌价格表确认现有价格。美元兑人民币仍为 `6.6702`（美联储 H.10 于 2026-10-26 发布，观测日期为 2026-10-23）。最新系列范围与排除规则不变；Kimi K2 访问限制和 xAI 图像、语音更新不属于保留模型范围。本次来源读取与核验均无错误。

- 2026-10-30 重新核验全部八家厂商：无符合收录条件的新增模型或 token 价格变化，仍覆盖 36 个模型、51 条价格记录。OpenAI Standard 长短上下文 Markdown 表格及 Kimi 页面内嵌价格表确认现有价格。美元兑人民币仍为 `6.6702`（美联储 H.10 于 2026-10-26 发布，观测日期为 2026-10-23）。最新系列范围及排除规则不变；Gemini 3.8 Flash 不属于最新 Gemini 4 系列，xAI 图像及语音更新不在本表范围内。首次 OpenAI Markdown 抓取及本地终端编码出现错误，改用直接请求和 UTF-8 输出后已完成核验。

- 2026-10-29 已重新核验全部八家厂商：没有符合收录条件的新模型，也没有模型 token 价格变化；仍为 36 个模型、51 条价格记录。OpenAI Standard 长短上下文 Markdown 表格及 Kimi 页面内嵌价格表确认现有价格。美元兑人民币仍为 `6.6702`（美联储 H.10 于 2026-10-26 发布，观测日期为 2026-10-23）。最新系列范围和排除项不变；Kimi K2 退役公告涉及已排除的旧系列。首次 Markdown 读取、Kimi HTTP 请求和本地终端编码曾出现错误，随后通过替代读取方式和 UTF-8 输出完成核验。

- 于 2026-10-28 复核全部八家厂商：无符合条件的新模型或 token 单价变化，仍为 36 个模型、51 条价格记录。OpenAI Standard 长短上下文 Markdown 表格和 Kimi 内嵌价格表均确认现有费率。美元兑人民币汇率更新为 `6.6702`（Federal Reserve H.10 发布于 2026-10-26，观测日期为 2026-10-23），并重新计算人民币约价。最新系列范围及排除项不变。初次 Markdown 抓取及 Kimi HTTP 请求出现错误，已通过替代直接抓取方式完成核验。

- 2026-10-27 重新核查全部八家厂商：新增 GPT-6.1 Terra（API ID `gpt-6.1-terra`），每 1M tokens 的 Standard 缓存命中/输入/输出为 USD `0.05/1/5`（输入不超过 272K）和 `0.10/2/7.5`（输入超过 272K）。现覆盖 36 个模型、51 条价格记录。原有 token 单价和倍率基准不变。OpenAI 官方价格 Markdown 包含完整 Standard 长短上下文表；浏览器快照超时后，已从 Kimi 官方页面内嵌表格数据核实价格。USD/CNY 仍为 `6.6861`（当前最新可用的美联储 H.10 发布日期为 2026-10-19，数据日期为 2026-10-16）。最新系列范围及既有排除项保持不变。

- 当前收录规则（2026-10-24 更新）：OpenAI、Anthropic、xAI 保持既有范围（GPT-5.4+、Claude 4.7+、Grok 4.5+）；其他厂商仅收录最新系列：DeepSeek V4.1、GLM-5.3、Gemini 4、Kimi K3.1、小米 MiMo V2.6，包含系列内符合条件的变体。旧系列即使仍可调用也不再收录。现覆盖 36 个模型、51 条价格记录，保留价格、倍率基准和 USD/CNY 均不变。本规则优先于下方历史更新记录。

- 2026-10-26 重新核查全部八家厂商：未发现符合收录条件的新模型或 token 单价变化，仍覆盖 35 个模型、49 条价格记录。完整加载的 Kimi 价格总览与展开后的 OpenAI Standard 长短上下文表确认保留价格，其余六家官方价格页也与现有记录一致。USD/CNY 仍为 `6.6861`（当前最新可用的美联储 H.10 发布日期为 2026-10-19，数据日期为 2026-10-16）。倍率基准、最新系列范围、已弃用模型排除规则及其他排除项均不变。

- 2026-10-25 重新核查全部八家厂商：未发现符合收录条件的新模型或 token 单价变化，仍覆盖 35 个模型、49 条价格记录。完整加载的 Kimi 价格总览与展开后的 OpenAI Standard 长短上下文表确认保留价格，其余六家官方价格页也与现有记录一致。USD/CNY 仍为 `6.6861`（美联储 H.10，2026-10-19 发布，数据日期为 2026-10-16）。倍率基准、最新系列范围、已弃用模型排除规则及其他排除项均不变。

- 2026-10-24 重新核查全部八家厂商：新增 Kimi K3.1 Pro 和 Kimi K3.1 Pro Highspeed（API ID `kimi-k3.1-pro`、`kimi-k3.1-pro-highspeed`），缓存命中/输入/输出为每 1M tokens USD `0.20/2/10` 和 `0.20/4/20`，已通过完整加载的官方价格总览及模型指南核实。官方明确 K3.1 为新系列，因此按最新系列规则移除 Kimi K3。现覆盖 35 个模型、49 条价格记录。其他保留模型的 token 单价、倍率基准及 USD/CNY `6.6861`（美联储 H.10，2026-10-19 发布）均不变。展开后的 OpenAI 长短上下文表及 Claude 价格表确认保留价格。其他排除项保持不变。

- 2026-10-23 重新核查全部八家厂商：未发现符合收录条件的新模型或 token 单价变化。按排除已弃用模型的规则移除 GPT-5.4 Nano：OpenAI 已于 2026-10-01 宣布弃用，计划于 2027-04-01 停止 API 服务，推荐替代模型为 GPT-6 Luna。现覆盖 34 个模型、48 条价格记录。完整加载的 Kimi 总览及展开后的 OpenAI 长短上下文表确认保留模型的价格。倍率基准和 USD/CNY `6.6861`（美联储 H.10，2026-10-19 发布）均不变。最新系列范围及其他排除项保持不变。

- 2026-10-22 重新核查全部八家厂商：新增 GLM-5.3-FlashX-Legal（API ID `glm-5.3-flashx-legal`），官方价格表及模型文档确认缓存命中/输入/输出为每 1M tokens USD `0.075/0.37/1.25`。移除已于 `2026-10-21 10:00 UTC+8` 正式下线的 Xiaomi MiMo-V2.5 和 MiMo-V2.5-Pro。现覆盖 48 个模型、64 条价格记录。保留模型的 token 单价与倍率基准不变，MiMo-V2.6-Flash 现为唯一缓存命中/输出基准。USD/CNY 仍为 `6.6861`（美联储 H.10，2026-10-19 发布）。完整加载的 Kimi 总览和展开后的 OpenAI 长短上下文表确认原有价格。GLM-5-Turbo 仍未出现在官方价格表中，保留旧值并标记为 `unverified`。其他既有排除项保持不变。

- 2026-10-21（北京时间 10:00 前）重新核查全部八家厂商：未发现符合收录条件的新模型或已核实的 token 单价变化，仍覆盖 49 个模型、65 条价格记录。按美联储 H.10 于 2026-10-19 发布的 2026-10-16 数据，将 USD/CNY 更新为 `6.6861` 并重算人民币约价；美元单价和倍率不变。完整加载的 Kimi 总览及展开后的 OpenAI 长短上下文价格表确认原有价格。MiMo-V2.5 与 MiMo-V2.5-Pro 在 `2026-10-21 10:00 UTC+8` 前仍可用，截止前保留按 V2.6 路由价格计费的两行。GLM-5-Turbo 仍未列入官方价格表，继续标记为 `unverified`。新列出的 gpt-rosalind-discovery 属于专用生命科学模型，不纳入本比较；图像/音频/视频/实时/TTS 及其他既有排除项保持不变。

- 2026-10-20 重新核查全部八家厂商：未发现符合收录条件的新模型或已核实的 token 单价变化。仍覆盖 49 个模型、65 条价格记录；美元单价、倍率与 USD/CNY `6.6920`（美联储 H.10 最新一期，2026-10-13 发布）均不变。Kimi 官方价格总览确认保留的四个价格。DeepSeek `deepseek-flash` 仍由快照 `DeepSeek-V4.1-Flash-1017` 提供服务，V4 Pro 单价不变。Claude、OpenAI、Gemini、xAI 与 Z.AI 价格表均与现有记录一致。小米仍只列出 V2.6 价格；MiMo-V2.5 与 MiMo-V2.5-Pro 请求自动路由至 V2.6，旧 ID 将于 `2026-10-21 10:00 UTC+8` 失效，在此之前保留两行。GLM-5-Turbo 仍未出现在 Z.AI 官方价格表中，沿用此前数值并标记为 `unverified`。图像/音频/视频/实时/TTS 模型及低于 4.5 的 Grok 版本继续排除。

- 2026-10-19 重新核查全部八家厂商：未发现符合收录条件的新模型或已核实的 token 单价变化。仍覆盖 49 个模型、65 条价格记录；美元单价、倍率与 USD/CNY `6.6920`（美联储 H.10 最新一期，2026-10-13 发布）均不变。Kimi 官方价格总览确认保留的四个价格。DeepSeek `deepseek-flash` 仍由快照 `DeepSeek-V4.1-Flash-1017` 提供服务，V4 Pro 单价不变。Claude、OpenAI、Gemini、xAI 与 Z.AI 价格表均与现有记录一致。小米仍只列出 V2.6 价格；MiMo-V2.5 与 MiMo-V2.5-Pro 请求自动路由至 V2.6，旧 ID 将于 `2026-10-21 10:00 UTC+8` 失效，在此之前保留两行。GLM-5-Turbo 仍未出现在 Z.AI 官方价格表中，沿用此前数值并标记为 `unverified`。图像/音频/视频/实时/TTS 模型及低于 4.5 的 Grok 版本继续排除。

- 2026-10-18 重新核查全部八家厂商：未发现符合收录条件的新模型或已核实的 token 单价变化。仍覆盖 49 个模型、65 条价格记录；美元单价、倍率与 USD/CNY `6.6920`（美联储 H.10 最新一期，2026-10-13 发布）均不变。Kimi 官方价格总览确认保留的四个价格。DeepSeek `deepseek-flash` 现由快照 `DeepSeek-V4.1-Flash-1017` 提供服务，单价不变；Search 与 Fetch 工具费用（各为每 1,000 次成功请求 USD `0.75`，不计入本表）经 DeepSeek Harness、Claude Code 和 Codex 调用时暂免，按次计费自北京时间 `2026-11-01 00:00` 开始。小米仍只列出 V2.6 价格；MiMo-V2.5 与 MiMo-V2.5-Pro 请求自动路由至 V2.6，旧 ID 将于 `2026-10-21 10:00 UTC+8` 失效，在此之前保留两行。GLM-5-Turbo 仍未出现在 Z.AI 官方价格表中，沿用此前数值并标记为 `unverified`。图像/音频/视频/实时/TTS 模型及低于 4.5 的 Grok 版本继续排除。

- 2026-10-17 重新核查全部八家厂商：未发现符合收录条件的新模型或已核实的 token 单价变化。仍覆盖 49 个模型、65 条价格记录；美元单价、倍率与 USD/CNY `6.6920`（美联储 H.10 最新一期，2026-10-13 发布）均不变。Kimi 官方价格总览确认保留的四个价格。DeepSeek 价格页新列出 Search 与 Fetch 工具费用（各为每 1,000 次成功请求 USD `0.75`），属于工具费用，不计入本表。小米价格页仍只列 V2.6 价格；MiMo-V2.5 与 MiMo-V2.5-Pro 请求已自动路由至 V2.6，模型 ID 将于 `2026-10-21 10:00 UTC+8` 失效，因此两行保留至该时间。GLM-5-Turbo 仍未出现在 Z.AI 官方价格表中，沿用此前数值并标记为 `unverified`。图像/音频/视频/live/TTS 模型以及低于 4.5 的 Grok 版本继续排除。

- 2026-10-16 重新核查全部八家厂商：未发现符合收录条件的新模型或已核实的 token 单价变化。仍覆盖 49 个模型、65 条价格记录；美元单价、倍率与 USD/CNY `6.6920`（美联储 H.10 最新一期，2026-10-13 发布）均不变。Kimi 官方价格总览确认保留的四个价格。Gemini 价格页新列出的 Gemini Robotics ER 2 Preview（专用具身推理模型）和 Gemini Embedding 2（embeddings）不纳入。小米价格页仍只列 V2.6 价格；MiMo-V2.5 与 MiMo-V2.5-Pro 请求已自动路由至 V2.6，模型 ID 将于 `2026-10-21 10:00 UTC+8` 失效，在此之前保留两行。GLM-5-Turbo 仍未出现在 Z.AI 官方价格表中，保留旧值并标记为 `unverified`。图像/音频/视频/live/TTS 模型及低于 4.5 的 Grok 版本继续排除。

- 2026-10-15 重新核查全部八家厂商：新增 Gemini 4 Argon（API ID `gemini-4-argon`），这是 Google 新发布的稳定版旗舰推理模型。当前 Standard 缓存命中/输入/输出为每 1M tokens USD `0.10/2/10` 的推出价，有效至 `2026-11-30`；自 `2026-12-01` 起为 USD `0.20/4/20`。该模型采用与输出共享的 `1,048,576` tokens 统一上下文窗口（默认输出上限 `65,536`，long decode 最高 `1,048,576`），仅支持隐式缓存。现覆盖 49 个模型、65 条价格记录。未发现其他符合收录条件的新模型或已核实的 token 单价变化；原有美元单价与倍率基准不变。人民币约价按 USD/CNY `6.6920` 重算（美联储 H.10 于 2026-10-13 发布的 2026-10-09 数据）。小米价格页仍只列 V2.6 价格；MiMo-V2.5 与 MiMo-V2.5-Pro 请求已自动路由至 V2.6，模型 ID 将于 `2026-10-21 10:00 UTC+8` 失效，在此之前保留两行。GLM-5-Turbo 仍未出现在 Z.AI 官方价格表中，保留旧值并标记为 `unverified`。图像/音频/视频/live/TTS 模型及低于 4.5 的 Grok 版本继续排除。

- 2026-10-14 重新核查全部八家厂商：未发现符合收录条件的新模型或已核实的 token 单价变化。仍覆盖 48 个模型、64 条价格记录；美元单价、倍率及 USD/CNY 6.7038 均未变化。Kimi 官方价格总览确认了四条保留价格。小米价格页现仅列出 V2.6 价格行，并将 MiMo-V2.5 与 MiMo-V2.5-Pro 标为即将弃用；自北京时间 `2026-10-14 18:00` 起请求自动路由至 V2.6，模型 ID 于 `2026-10-21 10:00` 失效，两行在此之前继续保留。GLM-5-Turbo 仍未出现在 Z.AI 官方价格表中，继续保留旧值并标为 `unverified`（待核验）。图像、音频、视频及受限研究模型继续排除。

- 2026-10-13 重新核查全部八家厂商：未发现符合收录条件的新模型或已核实的 token 单价变化。仍覆盖 48 个模型、64 条价格记录；美元单价、倍率及 USD/CNY 6.7038 均未变化。Kimi 官方价格总览确认了四条保留价格。小米新公告 MiMo-V2.5 与 MiMo-V2.5-Pro 的请求将自北京时间 `2026-10-14 18:00` 起自动路由至 V2.6，模型 ID 仍于 `2026-10-21 10:00` 失效；两行在此之前继续保留。GLM-5-Turbo 仍未出现在 Z.AI 官方价格表中，继续保留旧值并标为 `unverified`（待核验）。图像、音频、视频及受限研究模型继续排除。

- 2026-10-12 重新核查全部八家厂商：未发现符合收录条件的新模型或已核实的 token 单价变化。仍覆盖 48 个模型、64 条价格记录；美元单价、倍率及 USD/CNY 6.7038 均未变化。浏览器完整加载的 Kimi 官方价格总览确认了四条保留价格。GLM-5-Turbo 仍未出现在 Z.AI 官方价格表中，继续保留旧值并标为 `unverified`（待核验）。图像、音频、视频及受限研究模型继续排除。

- 2026-10-11 重新核查全部八家厂商：移除已弃用的 Gemini 3.5 Flash 和 Gemini 3.7 Flash，其请求分别自动路由至 Gemini 3.6 Flash 和 Gemini 3.8 Flash。现覆盖 48 个模型、64 条价格记录。未发现符合收录条件的新模型或已核实的 token 单价变化；保留记录的美元单价、倍率及 USD/CNY 6.7038 均未变化。浏览器完整加载的 Kimi 官方价格总览确认了四条价格。GLM-5-Turbo 仍未出现在 Z.AI 官方价格表中，继续保留旧值并标为 `unverified`（待核验）。

- 2026-10-10 重新核查全部八家厂商：未发现符合收录条件的新模型或已核实的 token 单价变化。仍覆盖 50 个模型、66 条价格记录；美元单价、倍率及 USD/CNY 参考汇率 6.7038 均未变化。浏览器完整加载的 Kimi 官方价格总览确认了保留的四条价格。GLM-5-Turbo 仍未出现在 Z.AI 官方价格表中，继续保留旧值并标为 `unverified`（待核验）。已更新 OpenAI 数据驻留备注：GPT-6 Sol/Luna 的欧盟驻留支持 Fast，GPT-6.1 Sol 的美国及欧盟驻留支持 Fast 和 Ultrafast。图像、音频、视频模型继续排除。

- 2026-10-09 重新核查全部八家厂商：未发现符合收录条件的新模型或已核实的 token 单价变化。仍覆盖 50 个模型、66 条价格记录；美元单价、倍率及 USD/CNY 参考汇率 6.7038 均未变化。浏览器完整加载的 Kimi 和 DeepSeek 官方价格页确认了原有价格。GLM-5-Turbo 仍未出现在 Z.AI 官方价格表中，继续保留此前数值并标为 `unverified`（待核验）。新列出的图像、音频、视频模型继续排除。

- 于 2026-10-08 再次复核全部八家厂商：Claude Sonnet 5.5 缓存读取现为每 1M tokens USD `0.10`，此前记录为 `0.20`；输入/输出仍为 USD `2/10`。已将命中倍率更新为 `35.71x`、人民币约价更新为 `0.67`，并调整表格排序。浏览器完整加载的 Kimi 官方价格总览确认了四条原有价格，已移除其待核验标记并将来源链接更新为总览页。仅 GLM-5-Turbo 仍待核验。未发现符合纳入规则的新模型，仍共 50 个模型、66 条价格记录；倍率基准和美元兑人民币参考汇率 6.7038 未变。新列出的图像、音频、视频模型继续排除。

- 2026-10-08 重新核查全部八家厂商：新增 Claude Haiku 5.5（API ID `claude-haiku-5-5`），按 100K 输入 tokens 阈值拆成两行。短上下文（<=100K）的缓存命中/输入/输出价为 USD `0.01/0.10/0.50`，长上下文（>100K）为 USD `0.05/0.50/2.50` / 1M tokens；与 GPT-6 Luna 短上下文并列输入价格基准。现覆盖 50 个模型、66 条价格记录；已有美元单价、倍率及 USD/CNY 6.7038 均未变化。四条 Kimi 记录和 GLM-5-Turbo 仍标为 unverified，保留此前数值。Haiku 5.5 支持 1M 上下文、128K 最大输出并使用新版 tokenizer；缓存写入、Batch、fast mode 和 US-only inference 加价不纳入主表。

- 2026-10-07 重新核查全部八家厂商：未发现符合纳入条件的新模型或已核实的 token 单价变化。仍覆盖 49 个模型、64 条价格记录；美元单价及倍率不变。人民币约价按 USD/CNY 6.7038 重算（美联储 H.10 于 2026-10-05 发布的 2026-10-02 数据）。四条 Kimi 记录和 GLM-5-Turbo 仍标记为 unverified，保留此前数值。

- 2026-10-06 重新核查全部八家厂商：未发现符合纳入条件的新模型或已核实的 token 单价变化。仍覆盖 49 个模型、64 条价格记录；美元价格、倍率及 USD/CNY 参考汇率 6.7110 均未变化。四条 Kimi 记录和 GLM-5-Turbo 仍标记为 unverified，保留此前数值。

- 2026-10-05 重新核查全部八家厂商：未发现符合纳入条件的新模型或已核实的 token 单价变化。仍覆盖 49 个模型、64 条价格记录；美元价格、倍率及 USD/CNY 参考汇率 6.7110 均未变化。四条 Kimi 记录和 GLM-5-Turbo 仍标记为 unverified，保留此前数值。

- 2026-10-04 重新核查全部八家厂商：未发现符合纳入条件的新模型或已核实的 token 单价变化。仍覆盖 49 个模型、64 条价格记录；美元价格、倍率及 USD/CNY 参考汇率 6.7110 均未变化。四条 Kimi 记录和 GLM-5-Turbo 仍标记为 unverified，保留此前数值。

- 2026-10-03 重新核查全部八家厂商：未发现符合纳入条件的新模型或已核实的 token 单价变化。仍覆盖 49 个模型、64 条价格记录；美元价格、倍率及 USD/CNY 参考汇率 6.7110 均未变化。四条 Kimi 记录和 GLM-5-Turbo 仍标记为 unverified，保留此前数值。

- 于 2026-10-02 复核全部八家厂商：未发现符合收录条件的新模型或已核实的 token 单价变化。仍为 49 个模型、64 条价格记录，美元单价、倍率及美元兑人民币参考汇率 6.7110 均未变。四条 Kimi 记录与 GLM-5-Turbo 继续保留旧值并标为待核验。

- 于 2026-10-01 复核全部八家厂商：未发现符合收录条件的新模型或已核实的 token 单价变化。仍为 49 个模型、64 条价格记录，美元单价、倍率及美元兑人民币参考汇率 6.7110 均未变。四条 Kimi 记录与 GLM-5-Turbo 继续保留旧值并标为待核验。已更新 GPT-6 Sol/Luna 的欧盟数据驻留说明：当前模型文档支持 Standard、Flex 和 Batch。

- 于 2026-09-30 复核全部八家厂商：新增 GPT-6.1 Sol（API ID `gpt-6.1-sol`），短/长上下文缓存命中、输入、输出单价分别为 USD `0.10/2/10` 和 `0.20/4/15` / 1M tokens，现共 49 个模型、64 条价格记录。已有美元单价及倍率基准未变；人民币约价按最新参考汇率 `1 USD = 6.7110 CNY` 重算。四条 Kimi 记录与 GLM-5-Turbo 仍无法核实当前价格，继续保留旧值并标为待核验。GPT-6.1 Sol 的缓存写入、Batch、Flex、Fast/Ultrafast 和区域加价不纳入主表。

- 于 2026-09-29 复核全部八家厂商：新增 Claude Sonnet 5.5（API ID `claude-sonnet-5-5`），每百万 tokens 缓存命中/输入/输出价格为 USD 0.20/2/10，现共 48 个模型、62 条价格记录。已有美元单价、倍率及美元兑人民币参考汇率 6.6975 均未变。四条 Kimi 记录与 GLM-5-Turbo 因当前官方页面未提供对应价格表，继续标为待核验。

- 于 2026-09-23 加入 xAI：新增 Grok 4.5、4.6、4.7，共 6 条上下文分层价格记录，现共 47 个模型、61 条价格记录。本次添加不改变已有模型价格、各列基准或人民币换算汇率。
- 用户指定 xAI 版本下限：只收录 Grok 4.5 及更新版本。排除更早代际的 Grok 4.20 系列、Grok 4.3 及 Grok Build 0.1；模型代际不按小数或字符串排序判断。
- xAI 采用公共 API 全球端点 Standard 价格。官方价格表对已纳入模型均标注输入达到 `200K`（`>=200K`）时，整个请求适用长上下文价；部分模型页面正文则写作“超过”，本表采用价格表明确标注的边界。Batch、Priority、美国区域加价、工具费用、Imagine/Voice 模型、重复别名和非公共 API 的 Grok 4.7 Fast 渠道版本不纳入。

- 于 2026-09-23 复核官方来源：新增 GPT-6 Sol、GPT-6 Luna、Claude Opus 5.5 和 Xiaomi MiMo-V2.6-Flash/Pro/Pro-UltraSpeed，当时共 44 个模型、55 条价格记录，随后另行加入 xAI。原有 47 行美元单价未变。输入倍率按 GPT-6 Luna 短上下文输入价 USD 0.10 重新计算，人民币约价按 `1 USD = 6.6975 CNY` 更新。Kimi 模型专属链接均跳转至不含价格表的总览页，GLM-5-Turbo 未出现在当前 Z.AI 价格表中；这五行保留旧值并标为 `unverified`（待核验）。
- 已排除的发现项：OpenAI chat-latest 与 Daybreak 别名、低于 OpenAI 版本下限的 gpt-5.3-codex、缺少缓存价格的 OpenAI gpt-5.4-pro 和 gpt-5.5-pro、专用网络安全模型 gpt-5.6-cyber 和专用生命科学模型 gpt-rosalind-research/discovery、OpenAI 图像/音频/视频/转录/deep research/工具行、已废弃或退役 Claude 行、没有单独价格表行的邀请制 Claude Mythos Preview、已退役的 DeepSeek V4 Flash Vision Exp 别名、Z.AI 免费或缺少缓存命中价格的文本行、Z.AI 视觉/图像/音频/视频/工具/agent 行、缺少可比缓存命中文本价格的 Gemini Omni Flash 与 Gemini Omni Flash Preview、低于 Gemini 版本下限的 Gemini 3 Flash Preview、专用具身推理模型 Gemini Robotics ER 2 Preview 与 Streaming Preview、Gemini Embedding 2、Gemini live/audio/TTS/图像生成模型、缺少缓存命中价格的 Kimi Moonshot V1 行、Kimi 促销和代金券、已退役的小米 MiMo V2 旧模型名，以及仅图像/音频/视频/工具计费项。
- 汇率采用近似值 `1 USD = 6.7030 CNY`。该汇率取自 Federal Reserve H.10 current release 中 `2026-12-18` 的 CHINA, P.R. YUAN 数据，发布时间为 `2026-12-21`；实际账单以服务商结算币种和付款时汇率为准。
- DeepSeek V4.1 Flash 使用官方 ID `deepseek-flash`。低谷缓存命中/输入/输出为 USD `0.003/0.15/0.60`，高峰为 `0.006/0.30/1.20` / 1M tokens。当前由快照 `DeepSeek-V4.1-Flash-1214` 提供服务。旧 `deepseek-v4-flash` 和 `deepseek-v4-flash-vision-exp` 已退役，其别名请求由 V4.1 Flash 服务并按新价计费。V4 Pro 按最新系列规则排除。官方当前高峰时段为周一至周五 UTC `01:00-04:00`、`06:00-10:00`，中国公共假日除外；其余时间、周末及中国公共假日全天均按低谷价计费。
- Xiaomi MiMo-V2.6-Flash、MiMo-V2.6-Pro 和 MiMo-V2.6-Pro-UltraSpeed 使用官方海外实时 API 价格。MiMo-V2.5 和 MiMo-V2.5-Pro 已于北京时间 `2026-10-21 10:00` 正式下线并从本表移除。国内价格已写入 CSV 备注；缓存写入当前限时免费，Batch 和联网搜索费用未纳入。小米价格页更新时间为 `2026-11-18`。
- Kimi K3.1 Pro 和 Pro Highspeed 价格已于 2026-10-24 通过官方价格总览核实，均支持自动缓存和 `1,048,576` tokens 上下文。5 分钟/1 小时 TTL 缓存写入费用分别为 Pro USD `2/4`、Highspeed USD `4/8` / 1M tokens，不计入主表，促销和代金券亦排除。API 访问需要成功充值（最低 USD 1）。K3 和 K2.x 按最新系列规则排除。
- Gemini Carbon（`gemini-4-carbon`，原名 `Gemini 4 Carbon`）自 `2026-12-01` 起执行官方付费 Standard 价格：缓存命中/输入/输出为每 1M tokens USD `0.20/4/20`（此前截至 `2026-11-30` 的首发优惠价为 USD `0.10/2/10`），且仅支持隐式缓存，因此不涉及显式缓存存储费用。Gemini 4 Argon（`gemini-4-argon`）已被官方标记为已弃用（自 `2026-12-15` 起 API 请求将自动路由至 `gemini-4-carbon`），已按已废弃模型排除规则移除。
- OpenAI GPT-5.4、GPT-5.5、GPT-5.6 和 GPT-6 使用直接 API Standard 价格。主模型按 `272K` 输入 tokens 阈值拆成短上下文和长上下文行；GPT-5.4 Mini 只列官方短上下文 Standard 价格。GPT-6 Sol 和 Luna 超出该阈值时，整个请求按 2 倍输入/缓存价和 1.5 倍输出价计费。GPT-5.6 Sol 的 Standard 促销价已于 `2026-11-30` 后结束，当前标准价为短上下文 USD `0.50/5/30`、长上下文 USD `1/10/45` / 1M tokens。缓存写入、Batch、Flex、Fast mode 未纳入主表；可用区域处理另加 `10%`，GPT-6 Sol/Luna 的欧盟数据驻留支持 Standard、Fast、Flex 和 Batch；GPT-6.1 Sol 的美国及欧盟数据驻留支持 Fast 和 Ultrafast。
- Claude Opus 5.5 于 `2026-09-22` 发布，官方 API ID 为 `claude-opus-5-5`。标准缓存命中/输入/输出价为每 1M tokens USD `0.20/4/20`，上下文窗口为 `1M` tokens，最大输出为 `128K` tokens。缓存读取为基础输入价的 0.05 倍；缓存写入、Batch、fast mode 和 US-only inference 加价未纳入。
- Anthropic Claude 使用标准 Claude API 全球路由价格。Claude Opus 5 已公开可用，官方 API ID 为 `claude-opus-5`，上下文窗口为 `1M` tokens，最大输出为 `128K` tokens。Claude Sonnet 5 的首发价（每 1M tokens 输入 USD 2、缓存命中 USD 0.20、输出 USD 10）现已成为标准价；Anthropic 已取消原定于 `2026-09-01` 的涨价。Claude Fable 5 和 Fable 5.1 已公开可用；Claude Mythos 5 和 Mythos 5.1 是 Project Glasswing limited availability。缓存写入、US-only inference、云市场价格和 fast mode premium 未折入主表。Opus 4.7 及更新 Opus、Claude Fable 5、Claude Mythos 5 和 Claude Sonnet 5 使用新版 tokenizer。
- Z.AI 最新系列已切换为 GLM-5.4（`glm-5.4`，每 1M tokens 缓存命中/输入/输出为 USD `0.26/1.4/4.4`，1M 上下文，128K 最大输出）；原 GLM-5.3 系列（`GLM-5.3`、`GLM-5.3-Flash`、`GLM-5.3-FlashX`、`GLM-5.3-FlashX-Legal`）已按最新系列规则同步移除。
- Z.AI 将已纳入的 GLM 文本模型 cached input storage 标为限时免费；本比较只纳入 cached input read 价格。
- 除非特别说明，本比较不包含 Batch、Flex、Fast mode、数据驻留、联网/工具调用费用、session runtime、缓存存储、缓存写入、免费档、促销、代金券和企业折扣等变体。

## 访问过的价格网址

- xAI pricing: https://docs.x.ai/developers/pricing
- xAI models: https://docs.x.ai/developers/models
- Grok 4.7: https://docs.x.ai/developers/models/grok-4.7
- Grok 4.6: https://docs.x.ai/developers/models/grok-4.6
- Grok Build 0.1: https://docs.x.ai/developers/models/grok-build-0.1
- Grok 4.20 Multi-Agent Beta: https://docs.x.ai/developers/models/grok-4.20-multi-agent-0309

- OpenAI deprecations: https://developers.openai.com/api/docs/deprecations
- OpenAI pricing: https://developers.openai.com/api/docs/pricing
- OpenAI gpt-5.4: https://developers.openai.com/api/docs/models/gpt-5.4
- OpenAI gpt-5.4-mini: https://developers.openai.com/api/docs/models/gpt-5.4-mini
- OpenAI gpt-5.4-nano: https://developers.openai.com/api/docs/models/gpt-5.4-nano
- OpenAI gpt-5.5: https://developers.openai.com/api/docs/models/gpt-5.5
- OpenAI gpt-5.6-luna: https://developers.openai.com/api/docs/models/gpt-5.6-luna
- OpenAI gpt-5.6-terra: https://developers.openai.com/api/docs/models/gpt-5.6-terra
- OpenAI gpt-5.6-sol: https://developers.openai.com/api/docs/models/gpt-5.6-sol
- OpenAI gpt-6.1-sol: https://developers.openai.com/api/docs/models/gpt-6.1-sol
- OpenAI gpt-6.1-terra: https://developers.openai.com/api/docs/models/gpt-6.1-terra
- OpenAI pricing Markdown: https://developers.openai.com/api/docs/pricing.md
- OpenAI gpt-6-sol: https://developers.openai.com/api/docs/models/gpt-6-sol
- OpenAI gpt-6-luna: https://developers.openai.com/api/docs/models/gpt-6-luna
- Claude Fable 5.2: https://platform.claude.com/docs/en/models/fable-5-2/overview
- Claude Mythos 5.2: https://platform.claude.com/docs/en/models/mythos-5-2/overview
- Claude Haiku 5.5: https://platform.claude.com/docs/en/models/haiku-5-5/overview
- Claude Sonnet 5.5: https://platform.claude.com/docs/en/models/sonnet-5-5/overview
- Claude Opus 5.5: https://platform.claude.com/docs/en/models/opus-5-5/overview
- Anthropic pricing: https://platform.claude.com/docs/en/about-claude/pricing
- DeepSeek pricing: https://api-docs.deepseek.com/quick_start/pricing/
- Z.AI pricing: https://docs.z.ai/guides/overview/pricing
- GLM-5.3-Flash/FlashX/FlashX-Legal model IDs: https://docs.z.ai/guides/vlm/glm-5.3-flash
- Kimi K3 pricing: https://platform.kimi.ai/docs/pricing/chat-k3
- Kimi K2.6 pricing: https://platform.kimi.ai/docs/pricing/chat-k26
- Kimi K2.7 Code pricing: https://platform.kimi.ai/docs/pricing/chat-k27-code
- Kimi pricing overview: https://platform.kimi.ai/docs/pricing/chat
- Xiaomi MiMo pricing: https://mimo.mi.com/docs/en-US/price/pay-as-you-go
- Gemini API pricing: https://ai.google.dev/gemini-api/docs/pricing
- Gemini models: https://ai.google.dev/gemini-api/docs/models
- Gemini 4 Argon: https://ai.google.dev/gemini-api/docs/models/gemini-4-argon
- Gemini deprecations: https://ai.google.dev/gemini-api/docs/deprecations
- Gemini 3.5 Flash (deprecated): https://ai.google.dev/gemini-api/docs/models/gemini-3.5-flash
- Gemini 3.7 Flash (deprecated): https://ai.google.dev/gemini-api/docs/models/gemini-3.7-flash
- Claude models overview: https://platform.claude.com/docs/en/about-claude/models/overview
- USD/CNY reference: https://www.federalreserve.gov/releases/h10/current/

- Kimi K3.1 Pro / Highspeed model guide: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart

- Gemini Carbon: https://ai.google.dev/gemini-api/docs/models/gemini-4-carbon
- Gemini Neon: https://aistudio.google.com/docs/models/gemini-4-neon
- Gemini Hydrogen: https://aistudio.google.com/docs/models/gemini-4-hydrogen

- GPT-6.2 Astra: https://developers.openai.com/api/docs/models/gpt-6.2-astra
- GPT-6.2 Sol: https://developers.openai.com/api/docs/models/gpt-6.2-sol
- Z.AI GLM-5.4: https://docs.z.ai/guides/llm/glm-5.4
- GPT-6.3 Astra: https://developers.openai.com/api/docs/models/gpt-6.3-astra
- Gemini Helium: https://aistudio.google.com/docs/models/gemini-helium
- Claude Opus 5.6: https://platform.claude.com/docs/en/models/opus-5-6/overview
- Claude Sonnet 5.6: https://platform.claude.com/docs/en/models/sonnet-5-6/overview
- Kimi K3.2 Flash guide: https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart
