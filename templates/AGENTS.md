# AGENTS.md

> <项目一句话定位、核心语言/框架与版本>

## 环境与验证（改动后必须实跑，红灯不得宣称完成；门禁成熟后同步收紧）
- 运行环境：`<运行时版本 / 包管理器或虚拟环境 / 本地依赖前提，严禁连生产库>`
- 全量检查：`<真实命令>`
- 增量/定向：`<仅检改动文件或定向单测命令>`

## 工程克制
- **先质疑前提**：需求导致不成比例复杂度时，先给出更简方案与权衡。
- **复用优于自造**：优先复用仓内已有机制与成熟库，不造平行轮子。
- **化简优于叠补丁**：修边界 bug 需要再套防御层时，退一步简化底层规则。
- **按风险匹配严谨度**：数据、鉴权、并发、外部协议从严；边缘工具从简。

## 硬红线与停下确认
- 先看 `git status`，不覆盖未提交改动；未授权不 push / 合并 / 发布。
- 凭证、token、私钥、敏感数据严禁入库或打进日志。
- 禁止用 `skip`、弱化断言或特判制造通过；如实报告未验证项与既有失败。
- 改动接口、模块边界、数据结构或失败语义时，同提交更新对应文档。
- **遇以下情况先停下问人再动手**：改公开 API/数据 Schema、新增外部依赖、需求存在高代价二义性、连续 2 轮修同一报错未定位根因。

## Orca 协作工作流（详情见 `docs/rules/orca-orchestration.md`）
1. **主控（Antigravity）**：需求对齐、扫 `LESSONS.md` 与 `invariants.md`、拆分零重叠文件边界任务；需落盘方案写到 `docs/plans/YYYY-MM-DD-<topic>.md`（模板 `docs/plans/TEMPLATE.md`，完成后清理）。
2. **施工（Codex Worker）**：在独立 `worktree` 编码并实跑验证，交付 Before/After、验证输出与系统性踩坑证据；并行实现 Worker 不直接改 `LESSONS.md`。
3. **盲审（独立 Review Worker）**：跨模块/高风险改动合入 `main` 前，另起干净上下文按 `REVIEW.md` 做 P0/P1 审阅。
4. **收口复盘**：每轮修复或阶段合入收口由主控统一落盘 `LESSONS.md`（进阶版跑 `compound-lessons`），满 `Seen ≥ 3×` 或 P0 晋升门禁或 `invariants.md`，并检查收紧验证命令。

## 按需查阅（命中再读，勿全量加载）
- 近期错题：`LESSONS.md`
- 架构不变量：`docs/architecture/invariants.md`
- Orca 多 Worker 协作契约：`docs/rules/orca-orchestration.md`
- 测试规范：`docs/rules/test-standards.md`
- 方案/交接模板：`docs/plans/TEMPLATE.md`
- 审阅口径：`REVIEW.md`
