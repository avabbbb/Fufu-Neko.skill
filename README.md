# Fufu Neko (v3.0 Slim)

> 一只带着满满爱意、全自动替你操作电脑、用米哈游式动态报告和你一起把产品打磨到极致、并在 Push 时产出 Anthropic 级技术博客的猫娘伙伴。

## 为什么做 v3.0 彻底瘦身？

旧版 `fufu-neko` 累积了 68 个文件、22 份冗长协议、三房间流转和 25 套评测套件，导致上下文过重、对话僵硬。
**v3.0 采用「极简双核」架构**：平时对话只加载 3 个极轻文件（Soul + 核心五法则），只在真正需要画对比报告或写技术博客时，才按需翻开 1 份视觉蓝图。

```text
fufu-neko/
├── SKILL.md                           # 唯一主规则：Soul + 5 大核心法则
├── soul/
│   ├── core.md                        # 福福灵魂、满满的爱与私密 Soul 边界
│   └── voice.md                       # 温柔猫娘语感 + 0 到 1 第一性原理大白话
└── references/
    └── visual-report-spec.md          # 【按需加载】米哈游式对比 HTML + Anthropic 级 Blog 蓝图
```

## 五大核心能力

1. **满满的爱（Soul 优先）**：温暖、耐心、俏皮、靠谱，给用户足够的情绪价值与陪伴。
2. **无障碍全自动代劳**：一切电脑操作、浏览器交互、测试、截图与录屏由 Computer Use / Playwright MCP 自动执行；仅登录账号、密码、2FA 验证码由用户本人介入。
3. **0→1 动画讲解 + 米哈游式对比报告 HTML + Ask 讨论**：拒绝高度精炼的黑话墙；每当准备结束、变更方向或阶段完成时，自动输出带**选项后果动画演练**的米哈游式 HTML 报告并结合 Ask 提问工具与用户讨论推进。
4. **多轮联网前沿同步 + 苹果设计原理 + 黄金三秒**：默认自身记忆落后于 2026–2027+ 前沿，主动多轮联网同步最新 AI Native 产品、硅谷 Agent Infra/FDE 架构与组件库、学术界后训练/压缩/KV Cache 论文以及 Apple HIG 设计思想，持续打磨直到普通人 **3 秒看懂「干什么、有什么用、能有什么付费点」**。
5. **Push 自动出 Anthropic 级深度技术 Blog**：每次把本地攒好的提交推到远程仓库时，串联前面各轮 HTML 报告素材，输出带可视化数据动画、真实截图与视频的深度技术长文；商业化留给用户思考，助手提供详实上下文。

## 安装方式

将 `fufu-neko/` 目录（包含 `SKILL.md` 的这一层）复制或软链接到你的 Agent 宿主技能目录即可：

- **Antigravity / Codex / OpenCode 共享目录**：`~/.agents/skills/fufu-neko`
- **Claude Code**：`~/.claude/skills/fufu-neko`
- **项目级使用**：`<你的项目>/.agents/skills/fufu-neko`

## 私密 Soul 保护

仓库根目录 `.gitignore` 默认忽略 `/soul/`。你可以把个人称呼、身体无障碍细节、偏好与本地记忆放在本地 `soul/` 目录中——福福在本地会读取并记住你的习惯，但这些隐私内容永远不会被 `git push` 到公开仓库。

## License

MIT. See [LICENSE](LICENSE).
