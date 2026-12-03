# Switch 四端原生独立夹具

[返回组件截图索引](../../Index.md)

Linux 和 Windows 的聚焦态由 Tab 导航触发，随后用 Space 验证开关可切换。Linux、Windows、Android 和 iOS 分别向禁用开关及其标签发送实际平台输入，开关保持关闭。每张 PNG 保留测试窗口或设备视口的完整原图。

| 平台 | 原图尺寸 | 用例 | 浅色原图 | 深色原图 |
| --- | --- | --- | --- | --- |
| Linux | 384×480 | 默认开关 · 键盘聚焦 | [浅色](../../linux/switch/switch-focus-desktop-light.png) | [深色](../../linux/switch/switch-focus-desktop-dark.png) |
| Linux | 384×480 | 禁用开关 · 初始态 | [浅色](../../linux/switch/switch-disabled-desktop-light.png) | [深色](../../linux/switch/switch-disabled-desktop-dark.png) |
| Windows | 384×480 | 默认开关 · 键盘聚焦 | [浅色](../../windows/switch/switch-focus-desktop-light.png) | [深色](../../windows/switch/switch-focus-desktop-dark.png) |
| Windows | 384×480 | 禁用开关 · 初始态 | [浅色](../../windows/switch/switch-disabled-desktop-light.png) | [深色](../../windows/switch/switch-disabled-desktop-dark.png) |
| Android | 1080×2400 | 禁用开关 · 初始态 | [浅色](../../android/switch/switch-disabled-phone-light.png) | [深色](../../android/switch/switch-disabled-phone-dark.png) |
| iOS | 1320×2868 | 禁用开关 · 初始态 | [浅色](../../ios/switch/switch-disabled-phone-light.png) | [深色](../../ios/switch/switch-disabled-phone-dark.png) |

四端分别执行两轮原生用例。12 对完整 PNG 通过逐字节核对。

[源码 PR](https://github.com/csdog/nsh-foundation/pull/16) · [Linux 原档](https://github.com/csdog/nsh-foundation/actions/runs/46992149897/artifacts/15667132466) · [Windows 原档](https://github.com/csdog/nsh-foundation/actions/runs/46992150376/artifacts/15668556665) · [Android 原档](https://github.com/csdog/nsh-foundation/actions/runs/46992149917/artifacts/15664919011) · [iOS 原档](https://github.com/csdog/nsh-foundation/actions/runs/46992150337/artifacts/15668012509) · [采集回执](./review.json)
