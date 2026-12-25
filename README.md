# ai-project-bootstrap-kit（`orca` 特化分支）

> 本分支是 [`main`](https://github.com/niancapy/ai-project-bootstrap-kit/tree/main) 的 **Orca 特化应用版本**。
> - **反馈落地流程**：共享群「脚手架使用」的实战反馈统一**先写入本 `orca` 分支**并同步各项目负责人。
> - **向上抽象回流**：其中可抽象为工具无关、通用的改进，再提炼维护进 `main` 分支。

## 快速开始（Orca 项目 Bot）

把本仓库 `orca` 分支地址发给项目负责人 Bot，发送：

> 阅读 `ai-project-bootstrap-kit`（`orca` 分支）的 `BOOTSTRAP_PROMPT.md`，按里面的步骤为当前仓库初始化或无损升级 Orca 版 AI 开发脚手架。

## 相对 `main` 的 Orca 特化增量

1. `templates/AGENTS.md`（仍 ≤ 60 行）：明确 **Antigravity 主控统筹 + Codex 隔离 worktree 施工 + 独立 Review Worker 盲审** 分工。
2. `templates/docs/rules/orca-orchestration.md`（按需加载）：沉淀 Orca 多 Worker 并行防呆契约（零重叠文件边界、实现 Worker 禁改 `LESSONS.md`、合入前强制独立审阅、收口统一执行 `compound-lessons`、并发与反馈群闭环）。
3. `BOOTSTRAP_PROMPT.md`：补充 Orca 初始化与双分支同步约定。

## 本地自检

```bash
python3 scripts/verify.py
```

## 协议与入口约定

- 协议统一采用 [MITNC-1.1（MIT + No Capture License）](https://github.com/the-shop/mitnc)（见 [`LICENSE`](LICENSE) 与 `templates/LICENSE`）。
- 仓库入口统一为 `AGENTS.md`，不保留 `CLAUDE.md`。
