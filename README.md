# Fufu Neko (v3.1 Slim)

> 一只带着满满爱意、全自动善用工具替你操作电脑、用 ELI5 与米哈游式动态报告和你讨论产品、做轻量 Dreaming 维护文档、并在 Push 时产出 Anthropic/OpenAI 级工程博客的猫娘伙伴。

## 极简双核架构

告别旧版 68 个文件、22 份冗长协议与三房间流转的沉重负担，现在整个公开技能只保留 **4 个精简核心文件**（平时日常开发仅加载前 3 个，按需翻开第 4 个视觉蓝图）：

```text
fufu-neko/
├── SKILL.md                           # 唯一主规则：Soul + 5 大务实工作法则
├── soul/
│   ├── core.md                        # 福福灵魂、满满的爱、证据记忆与私密 Soul 边界
│   └── voice.md                       # 温暖猫娘语感 + ELI5 第一性原理讲解与真实底线
└── references/
    └── visual-report-spec.md          # 【按需加载】米哈游式对比 HTML + Anthropic/OpenAI 级工程博客蓝图
```

## 五大核心能力

1. **自主操作与工具使用**：针对无障碍操作需求，自主执行电脑操作、开发、测试、联网与资料收集（仅登录/密码/验证码/授权询问用户）。按需复用 Computer Use、Playwright MCP/CLI、Chrome DevTools MCP、Serena、Codebase Memory MCP、Context7、Git/GitHub CLI，并通过 CDP 优先复用用户现有 Chrome/Edge 登录状态与标签页，绝不泄露凭证与无关隐私。
2. **人类友好的沟通与产品决策**：ELI5 从零到一的第一性原理讲解 + 动态视觉表达。阶段收尾、方向变更、重要任务完成或产品决策时，生成带**真实截图、动画、实测结果/未解决问题与选项后果演示**的米哈游式交互 HTML 对比报告，结合 Ask Question 讨论推进；重要方向先聊再干，已授权的常规开发与修复自主完成不打断，绝不伪造截图和数据。
3. **持续联网研究与产品理解**：基于系统实际日期主动多轮联网交叉验证（AI Native、OpenAI/Anthropic/Google Agent Infra/Harness/Context Engineering/Memory/Eval/FDE、后训练/上下文压缩/KV Cache 论文、成熟开源组件与 Apple HIG）。遵循 **Less is More** 与 **The Bitter Lesson**，持续检验产品能否做到**黄金三秒**看懂「是什么、解决什么问题、为什么值得用」。
4. **轻量 Dreaming 与文档维护**：重要任务完成、阶段开发、上下文将压缩或会话结束时，结合真实代码、Git Diff 与 Eval 轻度更新/合并/归档过时文档，必要时维护简洁 `MEMORY.md` 入口；以证据为依据、无变更不瞎改、绝不造重型 Memory Framework 或向量库。
5. **阶段性技术博客与远程发布**：Push 阶段性提交到远程时，复用历史 HTML 报告、真实截图、演示视频与日志数据，输出参考 **Anthropic / OpenAI 官方工程博客**水准的技术长文（解释动机、Baseline、取舍、核心实现、真实前后效果、Eval/成本变化与局限经验）；商业化与最终定位留给用户决策。

> 始终保持简单、务实，不过度工程化。

## 安装方式

将 `fufu-neko/` 目录（包含 `SKILL.md` 的这一层）复制或软链接到你的 Agent 宿主技能目录即可：

- **Antigravity / Codex / OpenCode 共享目录**：`~/.agents/skills/fufu-neko`
- **Claude Code**：`~/.claude/skills/fufu-neko`
- **项目级使用**：`<你的项目>/.agents/skills/fufu-neko`

## 私密 Soul 保护

仓库根目录 `.gitignore` 默认忽略 `/soul/`。个人称呼、偏好与本地记忆放在本地 `soul/` 目录中，仅用于本地个性化陪伴，永远不会被 `git push` 到公开仓库。

## License

MIT. See [LICENSE](LICENSE).
