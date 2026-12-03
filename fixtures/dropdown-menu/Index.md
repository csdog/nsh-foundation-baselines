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

## Web 独立夹具动画

深浅色各保留 12 张 Chromium 原始截图。浏览器按 CSS 过渡时间轴取样，打开和关闭各采 0、25、50、75、100 ms，并保留操作前与关闭稳定态。两种主题均验证菜单锚定位置、Escape 前焦点在菜单内及关闭后焦点回到触发器。

同一份打包产物重新启动浏览器复拍，两轮的 24 对动画帧和 2 对静态图均逐字节一致。静态原图逐字节匹配本页已归档的 Web 展开态。这组证据记录手动运行的 Web 独立夹具正常动效。标准 CI 门禁、减少动态效果和原生端的状态以各自报告为准。

| 主题 | 操作前 | 打开中点 | 关闭中点 | 关闭稳定态 |
| --- | --- | --- | --- | --- |
| 浅色 | [原图](./motion/web/light-before.png) | [50 ms](./motion/web/light-opening-050.png) | [50 ms](./motion/web/light-closing-050.png) | [原图](./motion/web/light-closed.png) |
| 深色 | [原图](./motion/web/dark-before.png) | [50 ms](./motion/web/dark-opening-050.png) | [50 ms](./motion/web/dark-closing-050.png) | [原图](./motion/web/dark-closed.png) |

[完整帧清单与复核记录](./motion/web/review.json) · [采集运行](https://github.com/csdog/nsh-foundation/actions/runs/46880682197) · [原始产物](https://github.com/csdog/nsh-foundation/actions/runs/46880682197/artifacts/15604270822)

正式可选入口在另一份独立构建中复拍，24 张动画原图仍逐字节匹配本次归档。 [入口复验](https://github.com/csdog/nsh-foundation/actions/runs/46889978498/artifacts/15610505765)

## 原生子菜单展开

桌面用键盘进入子菜单并验证返回父菜单后的焦点。移动端用触摸打开，点 Back 返回，再次打开并选择 Email。各端均保留完整原图。

| 平台 | 原图尺寸 | 浅色 | 深色 |
| --- | --- | --- | --- |
| Linux | 384×480 | [浅色](../../linux/dropdown-menu/dropdown-menu-standalone-submenu-desktop-light.png) | [深色](../../linux/dropdown-menu/dropdown-menu-standalone-submenu-desktop-dark.png) |
| Windows | 384×480 | [浅色](../../windows/dropdown-menu/dropdown-menu-standalone-submenu-desktop-light.png) | [深色](../../windows/dropdown-menu/dropdown-menu-standalone-submenu-desktop-dark.png) |
| Android | 1080×2400 | [浅色](../../android/dropdown-menu/dropdown-menu-standalone-submenu-phone-light.png) | [深色](../../android/dropdown-menu/dropdown-menu-standalone-submenu-phone-dark.png) |
| iOS | 1320×2868 | [浅色](../../ios/dropdown-menu/dropdown-menu-standalone-submenu-phone-light.png) | [深色](../../ios/dropdown-menu/dropdown-menu-standalone-submenu-phone-dark.png) |
| shadcn Base Nova | 384×480 | [浅色](./submenu/shadcn/dropdown-menu-submenu-child-open-light.png) | [深色](./submenu/shadcn/dropdown-menu-submenu-child-open-dark.png) |

桌面 NSH 与 shadcn 使用相同的 384×480 画布、(48, 224) 触发器原点和已展开的 Email 子菜单。Linux 的子菜单边界为 (188, 292) 130×147，Windows 为 (180, 292) 128×147，shadcn 为 (172, 289) 125×129。手机原图供触摸路径验收。

[shadcn 采集来源](./submenu/shadcn/provenance.json) · [依赖锁](./submenu/shadcn/package-lock.json)

[原生复拍回执](../dialog/dropdown-menu-and-dialog-review.json)
