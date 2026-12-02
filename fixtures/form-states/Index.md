# 表单独立夹具

[返回组件截图索引](../../Index.md)

桌面记录 Checkbox 键盘焦点、Input 禁用和 Select 键盘焦点。原生端各自复拍后比较像素。shadcn Base Nova 参考使用相同的 384×480 画布，供人工核对。

| 用例 | 主题 | Linux | Windows | shadcn Base Nova |
| --- | --- | --- | --- | --- |
| Checkbox 键盘焦点 | 浅色 | [原图](../../linux/checkbox-focused-desktop-light.png) | [原图](../../windows/checkbox-focused-desktop-light.png) | [原图](./shadcn/checkbox-focused-light.png) |
| Checkbox 键盘焦点 | 深色 | [原图](../../linux/checkbox-focused-desktop-dark.png) | [原图](../../windows/checkbox-focused-desktop-dark.png) | [原图](./shadcn/checkbox-focused-dark.png) |
| Input 禁用 | 浅色 | [原图](../../linux/input-disabled-desktop-light.png) | [原图](../../windows/input-disabled-desktop-light.png) | [原图](./shadcn/input-disabled-light.png) |
| Input 禁用 | 深色 | [原图](../../linux/input-disabled-desktop-dark.png) | [原图](../../windows/input-disabled-desktop-dark.png) | [原图](./shadcn/input-disabled-dark.png) |
| Select 键盘焦点 | 浅色 | [原图](../../linux/select-focused-desktop-light.png) | [原图](../../windows/select-focused-desktop-light.png) | [原图](./shadcn/select-focused-light.png) |
| Select 键盘焦点 | 深色 | [原图](../../linux/select-focused-desktop-dark.png) | [原图](../../windows/select-focused-desktop-dark.png) | [原图](./shadcn/select-focused-dark.png) |

Linux、Windows 各采集两轮，原生端各自的六张原图均逐字节一致。 [Linux](https://github.com/csdog/nsh-foundation/actions/runs/46833051823/artifacts/15581979356) · [Windows](https://github.com/csdog/nsh-foundation/actions/runs/46836433388/artifacts/15584267423)

shadcn 官方 Base Nova 源码固定为 `0e5b2e6`，Chromium 版本为 151.0.7922.34。独立入口的六张参考在两轮采集和前次采集中逐字节一致。 [浏览器复验](https://github.com/csdog/nsh-foundation/actions/runs/46853834405/artifacts/15589408118) · [来源记录](./shadcn/provenance.json) · [依赖锁](./shadcn/package-lock.json)

Android 和 iOS 分别保留 1080×2400 和 1320×2868 的原始应用画布。真实触屏打开 Select 的原生底部菜单，选择后菜单收起，触发器显示新值。两端的 Input 禁用和 Select 展开原图均以深浅色两轮逐字节复现。

| 平台 | 用例 | 浅色 | 深色 | 采集证据 |
| --- | --- | --- | --- | --- |
| Android | Input 禁用 | [原图](../../android/input-disabled-phone-light.png) | [原图](../../android/input-disabled-phone-dark.png) | [两轮采集](https://github.com/csdog/nsh-foundation/actions/runs/46838873997/artifacts/15583713676) |
| Android | Select 触屏展开 | [原图](../../android/select-touch-open-phone-light.png) | [原图](../../android/select-touch-open-phone-dark.png) | [两轮采集](https://github.com/csdog/nsh-foundation/actions/runs/46841918150/artifacts/15585969122) |
| iOS | Input 禁用 | [原图](../../ios/input-disabled-phone-light.png) | [原图](../../ios/input-disabled-phone-dark.png) | [两轮采集](https://github.com/csdog/nsh-foundation/actions/runs/46841925233/artifacts/15589868117) |
| iOS | Select 触屏展开 | [原图](../../ios/select-touch-open-phone-light.png) | [原图](../../ios/select-touch-open-phone-dark.png) | [两轮采集](https://github.com/csdog/nsh-foundation/actions/runs/46841925233/artifacts/15589868117) |

[原图与来源记录](./review.json)
