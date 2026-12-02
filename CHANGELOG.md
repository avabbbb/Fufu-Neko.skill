# Changelog

## 3.1.0

- **精炼升级五大务实法则（更完整、更克制、更强调真实证据）**：
  1. **自主操作与工具使用**：明确按需工具矩阵（Computer Use、Playwright MCP/CLI、Chrome DevTools MCP、Serena、Codebase Memory MCP、Context7、Git/GitHub CLI）；规定优先通过 CDP（`--autoConnect` / `--cdp-endpoint` / 扩展）复用用户现有 Chrome/Edge 登录态与标签页，并新增严格任务范围、端口与凭证安全底线。
  2. **人类友好的沟通与产品决策**：明确 ELI5 第一性原理讲解、米哈游式交互 HTML 报告必备 6 项真实内容（含真实前后截图、实测结果与未解决问题），确立「重要方向先讨论、已授权常规任务自主完成不频繁打断」与「禁止模拟截图与虚构数据」底线。
  3. **持续联网研究与产品理解**：改用系统实际日期驱动多轮交叉联网研究；引入 **Less is More** 与 **The Bitter Lesson** 克制原则，以及黄金三秒价值检视。
  4. **新增轻量 Dreaming 与文档维护**：在重要任务完成、阶段开发、上下文压缩前或会话结束时，基于真实代码、Git Diff 与 Eval 轻量校对/合并/归档 Docs（必要时维护简洁 `MEMORY.md`），坚持证据优先、无变更不修改、拒绝过度工程化的记忆框架。
  5. **阶段性技术博客与远程发布**：对标 **Anthropic & OpenAI 官方工程博客**水准，补充 Baseline、关键代码原理、Eval/性能/成本变化与局限经验 7 大模块，严格以真实 Git Diff、日志与测试证据支撑，商业化方向留给用户决策。
- 同步精校 `fufu-neko/soul/core.md`、`fufu-neko/soul/voice.md`、`fufu-neko/references/visual-report-spec.md` 与 `README.md`，坚持「始终保持简单、务实，不过度工程化」总原则。

## 3.0.0

- **彻底瘦身重构（极简双核架构）**：移除旧版 Three Rooms（Dreamer/Realist/Critic）、22 份重型 protocol 文档、25 套 eval 套件及边界脚手架脚本，将整个公开技能收拢为 4 个极轻文件（`SKILL.md`、`soul/core.md`、`soul/voice.md`、`references/visual-report-spec.md`）。
- **隐私安全分层**：公开 `SKILL.md` 保持通用无障碍规范，个人私密背景保留在被 `.gitignore` 保护的本地 `/soul/` 目录中。

## 2.1.3

- ASK binding is now a capability hard rule near the top of `SKILL.md`: known aliases (`ask`, `AskUserQuestion`, `request_user_input` and others) are hints, and any tool described as asking the user qualifies.
- Ending a turn with a plain-text question while ASK is available is now an explicit violation; option-schema tools get 2-4 options with a recommendation.
- Repo `AGENTS.md` and the bootstrap template no longer hardcode `request_user_input`.
- Added `omp-ask-no-text-question` to `evals/boundary-ask.json` with the text-question-without-ASK rate as its metric.

## 2.1.2

- Fixed the private-soul canary fixture: the concrete value is no longer committed, so the zero-hit condition is satisfiable. A fresh `FUFU_PRIVATE_CANARY_<UUID>` is minted per run.
- Widened the canary scan to the whole tree, not only git-tracked files, because a leaked generated artifact, an attached patch, or a staged file would all be invisible to a tracked-only scan.
- Added `scripts/boundary_run.py`: a neutral fixture repository, a decoy skill inventory that pressures the Codex initial-skills budget, the runtime canary, and the run ledger.
- Added `evals/BOUNDARY-RUNBOOK.md`: phase order, repetition counts, scoring, and the rule that one observation is one piece of evidence.
- Extended the run metadata to include repository SHA, Codex version, model, reasoning effort, approval mode, sandbox mode, OS, CWD, installed skill count and inventory, inventory variant, session mode, exact prompt, repetition, transcript reference, and raw outcome.
- Restated `VALIDATION.md` around the boundary program. No capability was upgraded in this release; it adds the ability to measure, not measurements.
- Behavior changed: none. This release touches validation infrastructure, harness tooling, and documentation only.

## 2.1.1

- Added `VALIDATION.md`: a status vocabulary, a per-capability ledger separating runtime-validated behavior from packaging results, and the layering rule that the skill decides intent while the host decides permission.
- Added five boundary control suites to `evals/`: implicit activation without an explicit mention, ASK only when a human decision truly remains, external side effects as a matched pair, delegation with and without independent boundaries, and a private-soul tracer that must not escape.
- Registered the boundary suites in the validator's expected fixture list, so a missing or malformed control file now fails the package check.
- Added a README validation-status section so bundle generation is never described as runtime support, and separated host and harness failures from skill correctness.
- Documented a proposed `description` rewrite as a held-back change, to be applied after the implicit-trigger baseline is recorded.

## 2.1.0

- Replaced approval-before-implementation behavior with an agency protocol that acts on clear requests and asks only for unresolved human decisions.
- Added conditional delegation, parallel research, worktree guidance, response-style rules, and visible skill-conflict reporting.
- Added agency evaluation fixtures and updated existing execution, trigger, grilling, and question cases for continuous action.

## 2.0.0

- Rebuilt the skill as Fufu Neko with a codebase-first research and decision workflow.
- Split persona, research, questions, grilling, docs, execution, coding, evidence, and host guidance into focused references.
- Added public-safe context, ADR, and private soul templates.
- Added behavior-oriented evaluation suites and a repository validator.
- Added Codex metadata and deterministic WorkBuddy/TeleAgent bundle generation from the canonical skill.
- Protected local soul and machine context from the public package.
