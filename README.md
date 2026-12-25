# ai-project-bootstrap-kit

一套**工具无关、极简起步、痛点驱动演进**的 AI 研发项目脚手架启动包，适用于任意 Coding Agent（Codex、Cursor、Windsurf、OpenCode、Antigravity、GitHub Copilot、Gemini CLI 等），单 Agent 或多分支并行皆适用。

核心原则：**冷启动极瘦（`AGENTS.md` ≤ 60 行）+ 按需查文档 + 错题 3 次晋升门禁**。

## 快速开始

### 方式 1：直接丢给任意 Coding Agent

把本仓库克隆/下载到目标项目旁的临时目录（或直接把本仓库地址发给正在目标项目工作的 Agent），发送：

> 阅读 `ai-project-bootstrap-kit/BOOTSTRAP_PROMPT.md`，按里面的步骤为当前仓库初始化 AI 开发脚手架。

- 默认安装**精简版**（核心 7 文件 + PR 模板，不给小项目加负担）；
- 大型项目或 Monorepo 可追加一句「启用进阶模式」；
- 老项目增量迁移会自动跳过业务代码修改，按近 60 天 `git log` 冷启动真实错题，并对历史红灯补增量检查命令。

### 方式 2：给已装旧版脚手架的项目增量升级

> 对照 `ai-project-bootstrap-kit/BOOTSTRAP_PROMPT.md` 将当前仓库已有脚手架无损增量补齐到最新版（保留已有定制规则、不改业务代码、不 commit/push），完成后清理临时目录并汇报差异。

## 仓库结构

```text
.
├── BOOTSTRAP_PROMPT.md                     # 给任意 Agent 执行的 5 步初始化 SOP
├── templates/
│   ├── AGENTS.md                           # 总入口地图（34 行，环境/验证/克制/红线/并行分工/路由）
│   ├── LICENSE                             # MITNC-1.1 协议模板（the-shop/mitnc）
│   ├── LESSONS.md                          # 活跃错题本（≤20 条，Seen ≥ 3× 或 P0 晋升毕业）
│   ├── REVIEW.md                           # 独立审阅口径（P0/P1/P2 降噪，不重复 CI 机械项）
│   ├── docs/
│   │   ├── architecture/
│   │   │   ├── invariants.md               # 机器拦不住的架构不变量与唯一真源
│   │   │   └── subsystems/README.md        # 子系统设计索引（进阶版）
│   │   ├── plans/TEMPLATE.md               # 落盘方案与跨窗口交接单模板
│   │   └── rules/test-standards.md         # 反 AI 灌水测试红线
│   └── .github/PULL_REQUEST_TEMPLATE.md    # 语义变更与实跑验证 PR 模板
├── optional/
│   ├── scripts/
│   │   ├── rule-index.mjs                  # 零依赖 Node.js 路径规则路由脚本（write/check/for）
│   │   └── rule-index.py                   # 零依赖 Python 3 路径规则路由脚本（write/check/for）
│   └── skills/
│       └── compound-lessons/SKILL.md       # 周期/合入收口错题复盘与验证收紧 Skill
└── scripts/verify.py                       # 本仓自检脚本（AGENTS.md 行数 + 双路由脚本端到端测试）
```

## 本地自检

```bash
python3 scripts/verify.py
```

## 协议

本项目采用 [MITNC-1.1（MIT + No Capture License）](https://github.com/the-shop/mitnc)，完整条款见根目录 [`LICENSE`](LICENSE)。
