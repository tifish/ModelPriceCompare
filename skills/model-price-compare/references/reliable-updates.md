# 可靠更新流程

以下命令从仓库根目录运行。Python 统一使用 `python -X utf8`，文件显式读写 UTF-8；不要依赖 Windows 默认 GBK，也不要把网页全文直接输出到默认编码终端。

## Windows 环境预检

- PowerShell 工具调用使用 `login: false`（外部启动使用 `-NoProfile`），避免用户 profile 被执行策略拦截。读取中文时显式指定 `Get-Content -Encoding utf8`，输出前设置 `$OutputEncoding = [Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()`。不修改机器执行策略。Windows PowerShell 5.1 不支持 `&&` 语句分隔符；串联依赖命令时不要使用 `&&`，改用逐行命令配合 `if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }`，或直接使用 Python 组合选项（如 `update_verification.py --build-and-validate`）。在 PowerShell 命令模式下用 `-or`/`-and` 组合 cmdlet（例如 `Test-Path`）时必须加括号 `(Test-Path ...) -or (Test-Path ...)`，否则 `-or` 会被解析为 cmdlet 参数并报错。
- 先检查解释器路径和版本。`WindowsApps/python.exe` 可能只是商店占位程序，不能当作可用 Python。优先检查 `py -3`；不可用时定位本机已有 Python，验证版本及标准库后用该解释器的绝对路径运行本文命令（PowerShell 使用 `&`）。不把机器专属路径写入共享脚本，不为此改全局 PATH 或自动安装环境。
- 提交前先用 `git ls-remote origin refs/heads/main` 检查连接。若 SSH 明确报代理程序不存在，检查 `~/.ssh/config` 中 ProxyCommand 的目标路径。仅在确认直接连接可用后，可用仓库局部 `git config --local core.sshCommand 'ssh -o ProxyCommand=none -o BatchMode=yes -o ConnectTimeout=15'` 固化备用路径；不改全局 SSH 配置。保持主机密钥验证。直连仍失败时报告阻塞，不盲目重试 push。
- 提交前检查 `git var GIT_AUTHOR_IDENT`。身份未配置时，核对仓库近期提交；在已有上下文明确支持且身份一致时，仅在仓库局部设置 `user.name` 和 `user.email`，不修改全局配置，不把用户邮箱写进共享脚本。身份有歧义则询问用户，不编造。
- `py`、`gh` 都是可选工具，先用 `Get-Command py,gh -ErrorAction SilentlyContinue` 检测。没有 `py` 时，检测 `Get-Command python,python3 -ErrorAction SilentlyContinue` 的非 WindowsApps 路径并验证标准库。即使已安装 `gh`，本机也可能未登录（报 `gh auth login`）；公开仓库的 Pages 状态校验统一使用 `python -X utf8 scripts/check_pages.py --sha SHA`（内部通过 `fetch_official.py` 优先读取 GitHub 官方公开 API `/actions/runs?per_page=20` 并在本地按 `head_sha` 精确匹配——规避 GitHub API 对 `dynamic` Pages 运行使用 `?head_sha=` 过滤可能返回空列表的问题，仅在最近 20 条均不匹配时回退查询 `?head_sha=SHA&per_page=10`——默认最多轮询 24 次、每次间隔 10 秒以覆盖约 3 分钟的慢速构建，再核对对应 `jobs_url` 中同 SHA 的 `build` 和 `deploy` 均成功），避免依赖 `gh` 登录状态。API 限流或无权限时明确报告，不能把上一次部署成功当成本次成功。无需为公开只读查询安装 CLI 或索取凭据。

## 官方来源读取

- 多来源抓取使用 `python -X utf8 scripts/fetch_sources.py OUTPUT_DIR [--from-previous PREV_DIR] [name=https://official-url ...]`，避免在 PowerShell 的 `python -c` 参数中嵌套字符串或函数定义（Windows 参数传递可能移除引号并导致 SyntaxError）。脚本会在 `OUTPUT_DIR/sources.json` 记录本次请求的 `sources` 与抓取结果；后续运行若上一次快照目录包含 `sources.json`，可直接通过 `--from-previous PREV_DIR` 复用全部来源并按需追加或覆盖单个 `name=https://...`，无需用临时命令从旧目录反查 URL。需要临时解析逻辑时也先写 UTF-8 脚本再执行。批量命令有任一来源失败即返回非零；逐项核对元数据和重试记录后才能使用结果。Windows 下 `rg` 的文件通配符使用 `rg PATTERN DIRECTORY -g '*.txt'`，不将通配符拼进文件路径。

- 新发现条目的详情链接必须从官方价格页、模型目录或文档索引中取得，不要按模型 ID 拼接 URL。OpenAI 可从 `https://developers.openai.com/api/docs/llms.txt` 找到模型目录；目录当前为 `https://developers.openai.com/api/docs/models/all.md`。价格页中的 model configuration 不一定有独立模型详情页（例如 `gpt-6-astra-law`）；需区分配置与独立 API 模型。遇到 404 不重复请求同一地址，改查官方索引及价格表；若仍不能确认收录资格，记录排除原因或待核实事项，不将该条目算作已核验的新模型。404 仍属于本次错误，不能自动 settle。
- OpenAI 完整 Standard 长短上下文表优先直接读取 `https://developers.openai.com/api/docs/pricing.md`。网页工具不支持 `text/markdown`，不要先用它打开 `.md` 再等待失败。使用 `python -X utf8 scripts/fetch_official.py URL --output PATH` 保存到临时目录。
- Gemini 价格入口 `https://ai.google.dev/gemini-api/docs/pricing` 也可能返回 Markdown，并重定向到 `https://aistudio.google.com/docs/pricing`；优先用同一抓取脚本读取，核对最终官方域名及 Standard 表。Google AI Studio 也会在 HTML 的 `<pre>` 中封装完整 Markdown；`inspect_sources.py` 保留此块，避免因正文过长漏掉模型。核对 `.clean` 中的最新系列标题、Standard 表和目录中的模型 ID；如果正文仍未提取，从原始 HTML 核对。没有原生 HTML 表格并不表示 Markdown 定价没有变化。网页工具的 unsupported content-type 不是价格核验成功；直接抓取成功后仍需保留本次错误记录。
- Kimi 价格概览 `https://platform.kimi.ai/docs/pricing/chat` 的正文提取可能漏掉价格表。用同一脚本获取 HTML，检查内嵌 `DocTable` 的 `columns`、`groups` 和 `rows`；逐列辨认 input、output、cached input、cache writes，不能将缓存写入列误当缓存命中列。只读取数据，不执行网页中的 JavaScript。结构变化时重新检查官方模型文档，不盲用旧解析结果。
- DeepSeek 使用带结尾斜杠的 `https://api-docs.deepseek.com/quick_start/pricing/`；无斜杠页面曾返回入门内容。HTTP 成功不代表取得价格表，必须核对页面标题、模型和实际价格字段。
- 小米 MiMo 必须直接抓取 `https://mimo.mi.com/docs/en-US/price/pay-as-you-go`；旧入口 `https://platform.xiaomimimo.com/docs/en-US/price/pay-as-you-go` 会重定向至 `https://mimo.mi.com/platform/docs/en-US/price/pay-as-you-go` 并返回仅含 `<div id="root"></div>` 的客户端 SPA 空壳（无 SSR 价格表）。`inspect_sources.py` 已内置 `is_empty_spa_shell` 告警以尽早暴露此类问题。
- 读取脚本仅对超时、连接错误（含响应读取阶段的 `ConnectionError` / `HTTPException` 断连）和指定临时 HTTP 错误进行最多三次 GET 请求，30 秒超时，间隔 1、2 秒，并发送 `Connection: close` 避免复用异常连接。无代理隧道时，自定义 HTTPS 连接还会对同一主机名解析出的多个 DNS 地址在 TCP 连接及 TLS 握手断连阶段依次故障转移（严格保留主机名与证书校验，遇到证书校验错误立即失败），避免标准库仅停在首个可建立 TCP 但重置 TLS 的地址。永久 HTTP 错误立即失败；成功后的元数据保留已发生的重试错误。
- 输出文件在失败时可能仍是旧文件：只有本次命令成功且内容核验通过才可使用。批量抓取 `fetch_sources.py` 若仅个别来源因瞬时远端断连（如 WinError 10054）失败，可仅对该失败来源执行一次有界 `fetch_official.py` 复抓（或改用另一官方入口），确认新写入文件后再继续核验，且仍须如实记录首次抓取失败（不自动 settle）。若仍无法核验则记录 `unverified`，不得声称无变化或自动 settle。工具限制、页面结构变化、外部故障分别处理，不无限重试，不对提交或 push 等写操作盲目重试。
- 此脚本支持网页和 Markdown 内容，但不自动判断厂商真实性、模型资格或价格是否完整；这些仍按技能的来源与收录规则逐项核验。

## 报告更新与验证

历史快照文件名可能不同（例如 `anthropic`/`claude`、`catalog`/`openai-models`、`fed`/`fx`）。查找并列出上一目录的文件时，优先运行 `python -X utf8 scripts/inspect_sources.py [CURRENT_DIR] --list-previous "$env:TEMP"`，不要在 PowerShell 中手写 `Where-Object { Test-Path ... -or ... }` 过滤目录；随后用 `inspect_sources.py --previous DIR --previous-name CURRENT=OLD` 显式映射。工具会报告缺失快照，不能将未比较的来源称为无变化。直接读取历史文件前先确认其存在。工具同时比较原始全文、可读文本（显式输出 `Readable text unchanged:` 并在变化时输出 unified diff）、HTML 表格（原始标记变化时继续核对去标签后的 `HTML table text unchanged`）和按括号边界精确提取的 Kimi `DocTable` 片段（导出 `extract_html_tables`、`extract_html_table_texts`、`extract_kimi_doctables` 及支持单参 `is_empty_spa_shell(raw, text=None)` 供复用），避免可读文本漏掉内嵌价格或被无关属性、nonce 与后续正文误报。

抓取后可运行 `python -X utf8 scripts/inspect_sources.py OUTPUT_DIR --previous PREVIOUS_DIR --output SUMMARY_PATH`（无需保存摘要时可省略 `--output`），生成可读 `.clean` 文本、来源差异和模型详情链接。需要保存检查摘要时始终使用 `--output PATH` 直接写入 UTF-8，不要用 Windows PowerShell 5.1 的 `>` 重定向到 `OUTPUT_DIR` 内的 `.txt` 文件（PowerShell `>` 默认写入 UTF-16LE BOM，会被 `*.txt` 扫描并导致解码失败）。此前即使是 `python -c` 中的正则引号也曾触发 PowerShell 解析错误；HTML、正则和差异解析统一使用脚本文件，不再把复杂解析嵌入 shell 参数。脚本跳过 script/style 和超长 hydration 文本，不执行网页代码；它只辅助检查，不能替代对原始内嵌价格表（如 Kimi DocTable）的核验，也不能把忽略的内容视为无变化。

1. 完成在线价格核验后，将中英文核验说明各写入一个 UTF-8 临时文本文件（单段），再运行：

   `python -X utf8 scripts/update_verification.py --date YYYY-MM-DD --en-note EN_PATH --zh-note ZH_PATH --build-and-validate`

   脚本保留原有文件的混合 LF/CRLF，避免仅改日期却重写整篇报告；同一段说明重复执行不会再次插入。它只记录核验结果，不负责核验价格。附加 `--build-and-validate` 时，仅在双语报告成功更新后才继续执行 `build_html.py` 和 `validate_reports.py`，避免在 Windows PowerShell 5.1 中误用 `&&` 串联命令。
2. 有实际价格变动时同步模型列表、CSV 和双语价格表。新增行后运行 `python -X utf8 scripts/sync_report_tables.py`，以 CSV 顺序同步双语表格及价格，避免手工插入行破坏同价条目的稳定排序；此脚本要求报告已有各模型行，缺失会失败，不会猜测翻译。随后运行 `python -X utf8 scripts/build_html.py`。
   更新汇率时，必须同时更新中文报告顶部和常设汇率说明中的数值、H.10 发布日期及观测日期；不能只更新本次核验段落而留下旧的来源日期。核对最新 H.10 的 CHINA, P.R. YUAN 行中最后一个非 ND 观测值，并检查常设说明与本次核验记录一致。历史核验段落保留当时数据。
3. 运行 `python -X utf8 scripts/validate_reports.py` 和 `git diff --check`。固定校验覆盖模型清单、非负价格、分类倍率、排序、双语表格所有价格和人民币换算、日期及网页内嵌数据。表头和分隔行按结构剔除，预期数据行数来自 CSV，不硬编码 51、52 或 53。
4. 修改上述脚本后运行 `python -X utf8 -m unittest discover -s scripts -p "test_*.py"`。如需比较 Git 历史文本，先分别解码并统一 CRLF/LF；用字节相等判断文本数据变化会误报。
5. 校验失败必须定位为产物错误还是检查逻辑错误，修正后重跑相关检查。价格一致性检查不能替代实时来源核验。提交前检查 diff 只包含预期改动；push 后核对远端提交及同一 SHA 的 Pages build/deploy 结果。

## 后续故障

常设汇率说明必须同时核对英文和中文版本；`validate_reports.py` 校验两处常设汇率及观测、发布日期，避免英文说明滞后于中文表格和网页。修改当次核验段落时，按日期定位完整段落，不对历史报告中的通用短语做全局唯一性断言或全局替换；历史中可能存在相同短语。临时更新脚本因匹配断言失败时，应停止后续构建，改为按日期限定段落后重跑，并如实记录本次错误。

README 历史内容混用 LF/CRLF；`.gitattributes` 对 `README*.md` 和 `model_price_comparison.csv` 启用 `cr-at-eol`，让 `git diff --check` 正确识别 CRLF，同时保留真正行尾空格等检查。不要为消除 CR 误报重写全部历史换行。修改此规则时用原有 README 混合换行及 CSV CRLF 的 diff 验证通过，并临时在新增行末插入空格确认检查仍会失败，随后恢复。

对本流程新出现的问题，修复当前运行后更新最接近根因的脚本或规则，补充有意义的回归场景。不要在报告中不断堆积操作技巧而不更新工具。汇报时区分已恢复错误、未解决问题和实际模型价格变化；自动 settle 继续遵循仓库 AGENTS.md。
