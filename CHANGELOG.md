# 变更记录

遵循语义化版本：修 bug → patch，新增能力 → minor，改变契约 → major。

## v1.4.21 — 2026-12-16

影响面：memo-txt(SKILL.md, agents/openai.yaml, references/excel-image-replace.md, scripts/bulk_edit.py, scripts/import_txt.py, scripts/web_readback.py, scripts/test_web_readback.py, version.json)

### 新增

- 新增官网写后独立回读 `web_readback.py` 与回归测试。

### 变更

- TXT、Excel 写后按 G4 v2 只复审差异或证据不足的卡；一致卡不重复截图，真实客户端显示单独报告。
- Excel 换图与 import-txt 的回读/回填边界同步更新。

## v1.4.20 — 2026-12-09

影响面：memo-txt(SKILL.md, README.md, agents/openai.yaml, references/cli-contract.md, references/series-sync.md, references/satellites.md, scripts/*.py, version.json)

### 变更

- 对齐系列同步框架与更新检查，统一 S0 入口和维护收尾路由。
- 保留 import-txt、登录交接、卡长策略与 web-media 的既有业务契约。

## v1.4.11 — 2026-12-06

影响面：memo-txt(SKILL.md, README.md, agents/openai.yaml, references/cli-contract.md, references/satellite-framework.md, references/series-sync.md, references/satellites.md, references/card-length-policy.json, scripts/check_updates.py, scripts/card_limits.py, scripts/import_txt.py, scripts/login_handoff.py, scripts/web_media.py, scripts/cli.py, scripts/test_*.py, version.json)

### 新增

- 新增 `import-txt` 入口：默认只预览，目标牌组未明确时先询问；选目标不等于授权正式导入。
- 新增手动登录后的导入交接与卡长策略/逻辑，支持已授权导入在登录后继续。
- 统一 S0 系列同步入口到 `references/series-sync.md`，新增只读更新检查与测试。

### 修复

- `web-media` 的鉴权、预览与导入边界同步更新；不把本地预览当正式导入。

## v1.4.2 — 2026-12-01

影响面：memo-txt(SKILL.md, CHANGELOG.md, references/container-format.md, references/import-guide.md, scripts/finalize_txt.py, scripts/import_guide.py, scripts/lint_txt.py, scripts/test_cli.py)

### 修复

- 牌组简介必须紧跟牌组名称，中间不能有空行；新增 `metadata_not_adjacent` 错误。
- 网页粘贴统一使用同批验收通过的 `web-paste.txt`，不再提示粘贴完整 TXT 容器。
- finalize/import guide 的 stderr 使用 UTF-8，避免 Windows 控制台编码错误；新增对应回归测试。

## v1.4.1 — 2026-11-25

影响面：memo-txt(SKILL.md, CHANGELOG.md, version.json, agents/openai.yaml)

### 修复

- 修正技能描述，去掉与当前 web-media 路线冲突的旧说明。

## v1.4.0 — 2026-11-24

影响面：memo-txt(SKILL.md, README.md, CHANGELOG.md, agents/openai.yaml, version.json, references/cli-contract.md, references/web-media.md, scripts/cli.py, scripts/web_media.py, scripts/test_cli.py, scripts/test_web_media.py)

- 新增 `web-media`：走官网 APKG 导入、含语法 TXT 导出和图片／音频引用回填，不调用 OpenAPI。
- 默认只预览目标 TXT；明确使用 `--commit` 才提交，提交结果不确定时不重试。原有离线 TXT 命令及 OpenAPI 图片回填不变。

## v1.3.18 — 2026-11-08

影响面：memo-txt(SKILL.md, README.md, CHANGELOG.md, references/cli-contract.md, scripts/cli.py, scripts/test_cli.py)

### 新增

- 增加稳定 CLI：`lint` / `finalize` / `guide` 统一入口，不再临时拼 TXT 容器或另写校验器。
- 增加 CLI 契约与 2 项调度测试；原有 `lint_txt.py` / `finalize_txt.py` / `import_guide.py` 作为实现细节保留。
- 交付说明继续要求原样使用 `finalize` 输出，不手写教程替代。

## v1.3.17 — 2026-11-04

影响面：memo-txt(技能名称、调用示例与系列引用) / memo-ankigo / memo-txt

- 将 Anki 迁移技能标识统一为 `memo-ankigo`，TXT 技能标识统一为 `memo-txt`，更新安装路径与系列引用。
- 本次仅调整命名与文档；Anki 历史迁移包格式保持兼容。

## v1.3.16 — 2026-11-03

影响面：memo-txtimporter(SKILL.md, README.md, CHANGELOG.md, references/image-backfill.md, references/satellite-framework.md, references/satellites.md)

### 变更

- MEMO-TXTIMPORTER: 表格渲染统一指向墨兰迪 Memo-Canvas。

## v1.3.15 — 2026-11-03

影响面：memo-txtimporter(SKILL.md, CHANGELOG.md, references/import-guide.md, references/import-guide.html, scripts/lint_txt.py, scripts/finalize_txt.py, scripts/import_guide.py, scripts/test_limits.py)

### 变更

- 按平台新规则区分单卡上限：专业版 5000 / 非专业版 2000 字符；本技能按更稳的 4500 / 1800 硬上限校验，4000 / 1600 软提醒。
- `finalize_txt.py` 增加 `--member pro|free`，按 UTF-16 单元统计原始卡正文；超硬上限直接失败，不再只打印提示。
- 未指定会员时默认按非专业版校验；调用方（MC）可传入已确认的 `member`，避免重复询问。
- 导入教程（Markdown/HTML/脚本）统一写明平台上限与建议上限。

## v1.3.14 — 2026-11-02

影响面：memo-txtimporter(scripts/check_updates.py, scripts/test_check_updates.py)

### 修复

- 继续同步 `memo-cardest` 1.9.0 的共用更新器：新增 `check --include-host`，S0 可只读比较主技能本地/远端 HEAD。
- `sync-framework --check` 恢复为 0；不影响 TXT 导入与制卡逻辑。

## v1.3.13 — 2026-11-02

影响面：memo-txtimporter(scripts/check_updates.py, scripts/test_check_updates.py)

### 修复

- 同步 `memo-cardest` 的共用更新器：补上主技能自更新、状态目录 fallback 与 `state_dir_not_writable` 的准确错误。
- 更新器副本与源文件保持一致，`sync-framework --check` 恢复为 0；不影响 TXT 导入与制卡逻辑。

## v1.3.12 — 2026-10-30


影响面：memo-txtimporter(README.md, references/satellites.md)

### 变更

- Memo 系列清单加入「卡跳跳 Memo-CardLink」，同步 README 系列表与 satellites。

## v1.3.11 — 2026-10-30

影响面：memo-txtimporter(README.md)

### 变更

- README 顶部增加「墨卡大师 · 专业制卡工作流」在线介绍页链接。

## v1.3.10 — 2026-10-28

影响面：memo-txtimporter(references/satellite-framework.md)

### 变更

- 文档中的发布器名称由 `skill-publisher` 更新为 `maimemo-publisher`，与当前技能名保持一致。

## v1.3.9 — 2026-10-26

影响面：memo-txtimporter(SKILL.md, scripts/import_guide.py, scripts/finalize_txt.py)

### 修复

- 导入教程与交付尾注改为把 GIF 复制到工作区并使用相对路径，修复客户端无法预览技能目录图片的问题。
- 新增 `scripts/import_guide.py` 供纯问答使用；`finalize_txt.py` 同步复制预览图。

## v1.3.8 — 2026-10-26

影响面：memo-txtimporter(SKILL.md, scripts/check_updates.py, scripts/test_check_updates.py) / memo-cardest(scripts/check_updates.py, scripts/test_check_updates.py)

### 修复

- 更新器与 cardest 对齐：状态锁竞争返回 `busy`，不再误报 `state_lock_failed`；锁获取带 2 秒退避重试，加锁前不读取被锁字节。

## v1.3.7 — 2026-10-25

影响面：memo-txtimporter(SKILL.md, scripts/finalize_txt.py) / memo-cardest(SKILL.md, references/txt-workflow.md)

### 修复

- 交付教程必须按普通 Markdown 粘贴，禁止用代码块包住；否则 GIF 只会显示成文字。`finalize_txt.py` 在 stderr 增加对应提示。

## v1.3.6 — 2026-10-25

影响面：memo-txtimporter(SKILL.md, scripts/finalize_txt.py) / memo-cardest(SKILL.md)

### 变更

- 新增 `scripts/finalize_txt.py`：先跑 `lint_txt.py`，通过后输出四步教程、GIF 绝对路径、5000 / 无总量限制说明和 `交付自检：导入教程已附`；校验失败退出 1。
- 交付规则改为必须原样附 `finalize_txt.py` 输出；删除 `scripts/import_guide.py`。

## v1.3.5 — 2026-10-25

影响面：memo-txtimporter(SKILL.md, scripts/import_guide.py)

### 修复

- 交付教程改为强制运行 `scripts/import_guide.py` 并贴出动图，不再只给文字步骤或 `import-guide.md` 链接。

## v1.3.4 — 2026-10-25

影响面：memo-txtimporter(SKILL.md, references/import-guide.md, references/import-guide.html)

### 修复

- 修正导入上限说明：单张卡片正文上限为 5000 字符，整份牌组的 TXT 导入没有总量限制；删除“单次粘贴 2000 字符、长文件分批”的错误说法。

## v1.3.3 — 2026-10-25

影响面：memo-txtimporter(SKILL.md, README.md, references/import-guide.md, references/import-guide.html, references/assets/import-menu-36b59d.gif, references/assets/import-dialog-36b59d.png, references/assets/import-flow-36b59d.gif)

### 新增

- 交付 TXT 时**自动附四步导入教程**，不等用户问；教程注明 2000 字符上限与“不代操作导入”。
- 新增「把 TXT 导入墨墨记忆卡」图文指南：四步操作、步骤截图与 GIF、导入前检查；SKILL.md 与 README 增加入口。
- 补充导入弹窗截图与填写要点：简单/专业模式、保持 `###` / `===` / `---` 默认、先看预览、2000 字符上限。
- 指南以文字为主、HTML 为离线辅助；截图裁掉了账号区域，只指示按钮位置。

## v1.3.2 — 2026-10-24

### 修复

- 图片回填幂等改为按资产判断（标记消失且本资产 `file.id` 存在），修复同卡第二张图被跳过。
- 回填验收改为「基线 + 仅替换标记行」的逐字符比较；写入响应的 content 不再冒充回读，需另发 GET。
- 补「TXT + 自动回填需要 API 凭证与单独授权」的前置说明，修正「直角/圆角」和「版本源未配置」的过期描述。
- 作为 cardest 支链在同一任务中调用时跳过自身 S0；更新器支持 `.git` 文件（worktree）。

## v1.3.1 — 2026-10-24

### 变更

- 新增 MIT `LICENSE`，README 补 License 说明。

## v1.3.0 — 2026-10-23

### 变更

- 支链更新框架升级到与墨卡大师同一代：启动同步、更新前核验远端/分支/目标版本，只做 fast-forward；非 git 安装、脏工作区、远端不符都会跳过并给出原因。
- 支链清单从 2 个补齐到 5 个（cardest、mineruocr、table、ankitransfer、qahelper），安装来源改为 GitHub 公开仓库，并接入已核验的 `version.json`。
- 移除过时的 `platform_marketplace` 配置与「去平台技能市场查找」说法，与 README 的 GitHub 分发一致。
- README 的「Memo 系列」表与 `references/satellites.md` 改由 `memo-series.json` 生成（`sync-series`）。

## v1.3.1 — 2026-10-24

### 变更

- 新增 MIT `LICENSE`，README 补 License 说明。

## v1.2.1 — 2026-10-19

### 变更

- 文档术语更新：发布器名称由 Memo-Publisher 改为 `skill-publisher`，与当前发布流程一致。

## v1.3.1 — 2026-10-24

### 变更

- 新增 MIT `LICENSE`，README 补 License 说明。

## v1.2.0 — 2026-10-16

- TXT 导入后用官方 OpenAPI 回填表格与配图。

