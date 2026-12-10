# Web 页面专项基准

收录桌面和手机宽度下的深浅色截图。原始 PNG 和报告来自同一次 Actions 运行。报告保存截图尺寸、实际对比区域和像素差异，用于视觉复审。

| 页面 | 整页或视口截图 | 独立示例 | 对照报告 |
| --- | --- | --- | --- |
| Create | [12 张完整预览画布](./create/canvas) · [48 张滚动状态](./create/scrollbars) | 256 张卡片，按预览和卡片归档 | [画布](./create/canvas/report.json) · [滚动条](./create/scrollbars/report.json) |
| Blocks | [16 张分类图集](./blocks/gallery) | [108 张独立示例](./blocks/examples) | [Blocks](./blocks/report.json) |
| Charts | [28 张分类整页](./charts/pages) | [272 张图表示例](./charts/examples) | [整页](./charts/pages/report.json) · [示例](./charts/examples/report.json) |
| Typeset | [20 张案例整页](./typeset/pages) | [20 张独立预览及 404 张内容块](./typeset/examples) | [整页](./typeset/pages/report.json) · [示例](./typeset/examples/report.json) |

Create 滚动截图覆盖 Preview 01 和 02。每种视口和配色记录六个位置，包含纵向起点、中点和末端，横向中点和末端，以及定制面板滚到底部。CI 校验了桌面滚动条拖动、手机滑动和 RTL。

Blocks 的 Signup 手机图集中，shadcn 的五个缩略图请求失败，影响深浅色两张参考图。Dashboard 和四个 Sidebar 桌面示例的固定边栏让参考图仅覆盖约 90.8% 至 99.8% 的像素，报告按实际覆盖区域比对。

- NSH 来源为 PR #36 的提交 `cb84fb4`。[源代码](https://github.com/csdog/nsh-foundation/commit/cb84fb41740d5fdcf49da3ba49a41bfcca417f6d) · [专项 Actions](https://github.com/csdog/nsh-foundation/actions/runs/48517148107)
- CI 使用 [Chrome for Testing 156.0.8078.80](./chromium-version.txt)，并记录了 [shadcn 参考提交](./shadcn-revision.txt)。参考图已随 PR #8 发布。[shadcn 参考图](https://github.com/csdog/shadcn-baselines/tree/795a3557045e2cbbcb7217c000e96340edd8cb1c) · [参考图 PR](https://github.com/csdog/shadcn-baselines/pull/8)
