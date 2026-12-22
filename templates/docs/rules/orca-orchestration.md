# Orca 多 Worker 协作契约

> **读取时机**：通过 Orca 拆分并行任务、派发 Codex Worker、组织独立 Review 或执行阶段合入收口之前
> **适用路径**：`AGENTS.md, LESSONS.md, REVIEW.md, docs/plans/**`

## 角色与边界
- **主控 Bot（Antigravity）**：与主人对齐需求、冻结跨模块接口、拆分零重叠文件边界、跟踪 Orca Items、把关合入与汇报，不直接大面积改业务代码。
- **实现 Worker（Codex）**：通过 `orca orchestration worker-start --worktree new-child --agent codex` 在隔离 worktree 施工，严禁越界修改未分配文件，**不直接编辑根目录 `LESSONS.md`**（防并行冲突），改在 `worker_done` 汇报中列出系统性踩坑证据。
- **独立 Review Worker**：跨模块或高风险改动合入 `main` 前必须另起干净上下文，按 `REVIEW.md` 只报 P0/P1，不复用实现 Worker 上下文自审。

## 合入收口与复利
- 每轮修复或阶段合入收口时，由主控统一执行 `compound-lessons`（或手动整理）：将本轮系统性踩坑落盘 `LESSONS.md`，满 `Seen ≥ 3×` 或 P0 晋升为自动检查/单测或 `docs/architecture/invariants.md`。
- 同步复核 `AGENTS.md`「环境与验证」，项目补齐测试或清零告警后及时收紧早期临时宽容命令。
- 复用同一任务线的 Worker 时优先 `orchestration send --to dispatch:<id>`，控制并发总量避免超出服务商并发上限。

## 脚手架反馈闭环
- 实战中发现脚手架本身可优化之处，统一在共享群「脚手架使用」反馈给 Miya：反馈默认先写入 `orca` 分支并同步各项目负责人，能抽象为通用的改进再提炼维护进 `main` 分支。
