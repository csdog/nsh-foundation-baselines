# Dropdown Menu 独立夹具

[返回组件截图索引](../../Index.md)

默认展开态，源码 `b0946ee073ceb9ea08889f2c8ae9f7dfcd0fd8ea`。两轮独立作业的五端深浅色 NSH 图全部逐像素一致。 [首轮](https://github.com/csdog/nsh-foundation/actions/runs/46809430638) · [复拍](https://github.com/csdog/nsh-foundation/actions/runs/46814007751) · [复核脚本](https://github.com/csdog/nsh-foundation/blob/35ef2b1711d9522a42074db15d217ccd11a70f88/scripts/ui-baseline/verify_visual_fixture_repeat.py)

| 平台 | 展开方式 | 原图尺寸 | 浅色 | 深色 |
| --- | --- | --- | --- | --- |
| Web | 锚定菜单 | 384×480 | [浅色](./default-open/web/light.png) | [深色](./default-open/web/dark.png) |
| Linux | 锚定菜单 | 384×480 | [浅色](./default-open/linux/light.png) | [深色](./default-open/linux/dark.png) |
| Windows | 锚定菜单 | 384×480 | [浅色](./default-open/windows/light.png) | [深色](./default-open/windows/dark.png) |
| Android | 触摸底部菜单 | 1080×2400 | [浅色](./default-open/android/light.png) | [深色](./default-open/android/dark.png) |
| iOS | 触摸底部菜单 | 1320×2868 | [浅色](./default-open/ios/light.png) | [深色](./default-open/ios/dark.png) |
| shadcn Base Nova | 锚定菜单 | 384×480 | [浅色](./default-open/shadcn/light.png) | [深色](./default-open/shadcn/dark.png) |

Web 和 shadcn 参考使用相同的 Chromium 151.0.7922.34、画布、菜单状态和锚点。NSH 菜单为 160×381，shadcn 菜单为 160×339。移动端保留完整触摸菜单窗口，同状态的 shadcn 触摸参考尚无。

归档使用首轮的 shadcn 参考。两轮浅色参考的触发器边缘有 22 个像素差 1 个通道值，几何、浏览器和上游来源一致。Android 两轮的宿主机内核构建号不同。设备、渲染器及两个主题的 PNG 字节一致。 [复核记录](./default-open/review.json) · [采集环境](./default-open/capture-provenance.json) · [参考依赖锁](./default-open/shadcn/package-lock.json)
