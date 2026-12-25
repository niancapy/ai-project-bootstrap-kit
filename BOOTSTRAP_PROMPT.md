# 初始化执行步骤

按以下 5 步为当前仓库初始化或增量升级通用 AI 脚手架（不绑定特定 Agent，单/多 Agent 及多分支并行皆适用）：

## 1. 安全检查
- 运行 `git status`，不得覆盖未提交改动；**初始化过程严禁顺手重构或修改任何业务代码**。
- 若目标文件已存在（包括旧版脚手架），保留原有有效规则并无损合并，禁止直接覆盖。
- 不要把本启动包提交进目标仓库；未经用户允许不 `git commit` / `git push`。

## 2. 探测仓库
- 读取构建/配置清单（`package.json`、`pyproject.toml`、`go.mod`、`Cargo.toml`、`Makefile`、CI 配置等）与顶层目录。
- 提取真实运行环境前提（运行时版本、包管理器/虚拟环境、本地依赖）与可执行检查、类型、测试命令（不编造不存在的命令）。
- 盘点已有 Agent 入口文件：
  - 全仓统一仅使用 `AGENTS.md`（跨工具开放标准入口），**禁止保留 `CLAUDE.md`**；
  - 若目标仓库已存在 `CLAUDE.md` 或 `GEMINI.md`，先将其有效规则合并入 `AGENTS.md`，随后**删除 `CLAUDE.md`**（`GEMINI.md` 同步删除或改为薄指针），并清理文档/脚本中对 `CLAUDE.md` 的冗余引用；
  - 仅当仓库已有或用户声明使用 Copilot（`.github/copilot-instructions.md`）等其他入口时，按需补一行指向 `AGENTS.md` 的薄指针。

## 3. 按档位落盘
- **默认精简版**：
  - `AGENTS.md`（从 `templates/AGENTS.md` 定制，**≤60 行**）
  - `LICENSE`（MITNC-1.1，从 `templates/LICENSE` 复制；若已有旧协议按要求替换为 MITNC-1.1 并同步包清单协议字段）
  - `LESSONS.md`
  - `REVIEW.md`（按本仓技术栈微调红线）
  - `docs/architecture/invariants.md`
  - `docs/rules/test-standards.md`
  - `docs/plans/TEMPLATE.md`
  - `.github/PULL_REQUEST_TEMPLATE.md`（若尚无）
- **进阶版（仅多包 Monorepo 或用户明确要求时）**：
  - 追加 `docs/architecture/subsystems/README.md`
  - 按本仓运行时二选一复制 `optional/scripts/rule-index.mjs`（Node）或 `optional/scripts/rule-index.py`（Python）到 `scripts/`，运行 `write` 生成 `docs/rules/rule-index.md`，并在 `AGENTS.md` 补上路由查询命令
  - 复制 `optional/skills/compound-lessons/SKILL.md` 到仓内 skills 目录（默认 `.agents/skills/compound-lessons/SKILL.md`），并**务必在 `AGENTS.md`「按需查阅」显式列出该路径、在工作流第 4 条写明每轮修复或阶段合入收口时触发执行**（避免放成静态文件被遗忘）

## 4. 填充与老项目增量迁移规则
- 用探测到的真实定位、环境、命令、目录名替换全部 `<...>`；无法从代码推断的业务红线用 `<!-- TODO: ... -->` 标注。
- 不把 linter / formatter / typechecker 已管规则写进 `AGENTS.md`；文档语言跟随仓库现有习惯。
- 保留 `AGENTS.md` 中多分支并行分工口径（实现分支不直接改 `LESSONS.md` 而是随汇报附证据，合入主分支前独立按 `REVIEW.md` 审阅，合入收口统一落盘错题）。
- **新项目**：`LESSONS.md` 活跃区留空，不编造错题；若初期因缺测试写了临时宽容验证命令，后续补齐门禁后需同步收紧 `AGENTS.md`。
- **老项目**：
  - 扫近 60 天 `git log` 中的 `revert` / `hotfix` / 重复修复记录，提炼 3–5 条真实高频踩坑写入 `LESSONS.md`；
  - `invariants.md` 先只登记当前真实的高危改动区、核心数据/状态真源与明显模块边界，其余留待后续改动补齐；
  - 若全量检查存在历史红灯，在 `AGENTS.md` 同时写出只校验改动文件的增量命令，待历史告警清零后同步收紧。

## 5. 自检与汇报
- 核对文档内所有仓内路径真实存在；若安装了 `rule-index`，运行 `write && check` 验证通过。
- 实跑基础检查确认未引入报错，并清理临时解压目录。
- 简洁汇报：落盘/合并的文件清单、写入的环境与验证命令、自检结果、需用户确认的 `TODO`。
