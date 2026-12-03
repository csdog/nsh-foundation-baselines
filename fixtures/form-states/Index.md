# 表单独立夹具

[返回组件截图索引](../../Index.md)

桌面记录 Checkbox 键盘焦点、Input 禁用和 Select 键盘焦点。原生端各自复拍后比较像素。shadcn Base Nova 参考使用相同的 384×480 画布，供人工核对。

| 用例 | 主题 | Linux | Windows | shadcn Base Nova |
| --- | --- | --- | --- | --- |
| Checkbox 键盘焦点 | 浅色 | [原图](../../linux/checkbox/checkbox-focused-desktop-light.png) | [原图](../../windows/checkbox/checkbox-focused-desktop-light.png) | [原图](./shadcn/checkbox-focused-light.png) |
| Checkbox 键盘焦点 | 深色 | [原图](../../linux/checkbox/checkbox-focused-desktop-dark.png) | [原图](../../windows/checkbox/checkbox-focused-desktop-dark.png) | [原图](./shadcn/checkbox-focused-dark.png) |
| Input 禁用 | 浅色 | [原图](../../linux/input/input-disabled-desktop-light.png) | [原图](../../windows/input/input-disabled-desktop-light.png) | [原图](./shadcn/input-disabled-light.png) |
| Input 禁用 | 深色 | [原图](../../linux/input/input-disabled-desktop-dark.png) | [原图](../../windows/input/input-disabled-desktop-dark.png) | [原图](./shadcn/input-disabled-dark.png) |
| Select 键盘焦点 | 浅色 | [原图](../../linux/select/select-focused-desktop-light.png) | [原图](../../windows/select/select-focused-desktop-light.png) | [原图](./shadcn/select-focused-light.png) |
| Select 键盘焦点 | 深色 | [原图](../../linux/select/select-focused-desktop-dark.png) | [原图](../../windows/select/select-focused-desktop-dark.png) | [原图](./shadcn/select-focused-dark.png) |

Linux、Windows 各采集两轮，原生端各自的六张原图均逐字节一致。 [Linux](https://github.com/csdog/nsh-foundation/actions/runs/46833051823/artifacts/15581979356) · [Windows](https://github.com/csdog/nsh-foundation/actions/runs/46836433388/artifacts/15584267423)

shadcn 官方 Base Nova 源码固定为 `0e5b2e6`，Chromium 版本为 151.0.7922.34。独立入口的六张参考在两轮采集和前次采集中逐字节一致。 [浏览器复验](https://github.com/csdog/nsh-foundation/actions/runs/46853834405/artifacts/15589408118) · [来源记录](./shadcn/provenance.json) · [依赖锁](./shadcn/package-lock.json)

Android 和 iOS 分别保留 1080×2400 和 1320×2868 的原始应用画布。真实触屏打开 Select 的原生底部菜单，选择后菜单收起，触发器显示新值。两端的 Input 禁用和 Select 展开原图均以深浅色两轮逐字节复现。

| 平台 | 用例 | 浅色 | 深色 | 采集证据 |
| --- | --- | --- | --- | --- |
| Android | Input 禁用 | [原图](../../android/input/input-disabled-phone-light.png) | [原图](../../android/input/input-disabled-phone-dark.png) | [浅色采集](https://github.com/csdog/nsh-foundation/actions/runs/46838873997/artifacts/15583713676) · [深色修订](https://github.com/csdog/nsh-foundation/actions/runs/46885707595/artifacts/15608174701) |
| Android | Select 触屏展开 | [原图](../../android/select/select-touch-open-phone-light.png) | [原图](../../android/select/select-touch-open-phone-dark.png) | [两轮采集](https://github.com/csdog/nsh-foundation/actions/runs/46841918150/artifacts/15585969122) |
| iOS | Input 禁用 | [原图](../../ios/input/input-disabled-phone-light.png) | [原图](../../ios/input/input-disabled-phone-dark.png) | [占位色修订](https://github.com/csdog/nsh-foundation/actions/runs/46889918828/artifacts/15615275239) |
| iOS | Select 触屏展开 | [原图](../../ios/select/select-touch-open-phone-light.png) | [原图](../../ios/select/select-touch-open-phone-dark.png) | [两轮采集](https://github.com/csdog/nsh-foundation/actions/runs/46841925233/artifacts/15589868117) |

[原图与来源记录](./review.json)

## Input 空值、键盘焦点与 Select 占位态

四个原生端补齐独立 Input 空值和收起的 Select 占位态。Input 截图后用原生输入验证焦点和实际值。Select 通过真实键盘或触屏选择后核对收起和选中值。

Linux 空值焦点图显示真实插入光标。Windows 用 Home 收起原生选区后拍摄空值焦点轮廓，再用原生输入验证后续可见光标。所有展示的首拍原图与各自的独立复拍逐字节一致。

| 平台 | 用例 | 浅色 | 深色 | 证据 |
| --- | --- | --- | --- | --- |
| Linux | Input 空值 | [原图](../../linux/input/input-empty-desktop-light.png) | [原图](../../linux/input/input-empty-desktop-dark.png) | [复拍](https://github.com/csdog/nsh-foundation/actions/runs/46884383018/artifacts/15606741871) |
| Linux | Input 键盘焦点 | [原图](../../linux/input/input-focused-desktop-light.png) | [原图](../../linux/input/input-focused-desktop-dark.png) | [复拍](https://github.com/csdog/nsh-foundation/actions/runs/46884383018/artifacts/15606741871) |
| Linux | Select 收起占位 | [原图](../../linux/select/select-placeholder-desktop-light.png) | [原图](../../linux/select/select-placeholder-desktop-dark.png) | [复拍](https://github.com/csdog/nsh-foundation/actions/runs/46879987631/artifacts/15604585431) |
| Windows | Input 空值 | [原图](../../windows/input/input-empty-desktop-light.png) | [原图](../../windows/input/input-empty-desktop-dark.png) | [复拍](https://github.com/csdog/nsh-foundation/actions/runs/46879987543/artifacts/15603922327) |
| Windows | Input 键盘焦点 | [原图](../../windows/input/input-focused-desktop-light.png) | [原图](../../windows/input/input-focused-desktop-dark.png) | [复拍](https://github.com/csdog/nsh-foundation/actions/runs/46891899417/artifacts/15611569965) |
| Windows | Select 收起占位 | [原图](../../windows/select/select-placeholder-desktop-light.png) | [原图](../../windows/select/select-placeholder-desktop-dark.png) | [复拍](https://github.com/csdog/nsh-foundation/actions/runs/46879987543/artifacts/15603922327) |
| Android | Input 空值 | [原图](../../android/input/input-empty-phone-light.png) | [原图](../../android/input/input-empty-phone-dark.png) | [复拍](https://github.com/csdog/nsh-foundation/actions/runs/46885707595/artifacts/15608174701) |
| Android | Select 收起占位 | [原图](../../android/select/select-placeholder-phone-light.png) | [原图](../../android/select/select-placeholder-phone-dark.png) | [复拍](https://github.com/csdog/nsh-foundation/actions/runs/46879987756/artifacts/15603744382) |
| iOS | Input 空值 | [原图](../../ios/input/input-empty-phone-light.png) | [原图](../../ios/input/input-empty-phone-dark.png) | [复拍](https://github.com/csdog/nsh-foundation/actions/runs/46889918828/artifacts/15615275239) |
| iOS | Select 收起占位 | [原图](../../ios/select/select-placeholder-phone-light.png) | [原图](../../ios/select/select-placeholder-phone-dark.png) | [复拍](https://github.com/csdog/nsh-foundation/actions/runs/46879987334/artifacts/15607848697) |

Android 深色及 iOS 深浅色 Input 的占位文字沿用组件主题色。既有移动基准中的修订仅涉及占位字形。 [完整原图与修订记录](./neutral-and-focus-review.json)

## Web 表单交互

独立 Web 夹具记录桌面键盘和手机触屏交互，包含双主题的 32 张首轮原图。 [Web 表单原图与验收记录](./web/Index.md)

## Select 禁用与错误态、iOS Input 键盘焦点

四个原生端各两轮运行禁用、错误两种真实 Select 示例。禁用态核对原生禁用声明与指针输入后仍未展开。错误态在独立画布上保留提示，再验证触发器可展开并选择 Banana。四端各四张首拍与复拍逐字节一致。桌面整幅客户区与固定 shadcn Base Nova 使用 384×480 同尺寸画布，移动端保留各自的 1080×2400 或 1320×2868 完整应用画布。Linux 错误边框比 shadcn 参考低 3 像素。

| 状态与主题 | Linux | Windows | Android | iOS | shadcn Base Nova |
| --- | --- | --- | --- | --- | --- |
| Select 禁用 · 浅色 | [原图](../../linux/select/select-disabled-desktop-light.png) | [原图](../../windows/select/select-disabled-desktop-light.png) | [原图](../../android/select/select-disabled-phone-light.png) | [原图](../../ios/select/select-disabled-phone-light.png) | [原图](./shadcn/select/select-disabled-light.png) |
| Select 禁用 · 深色 | [原图](../../linux/select/select-disabled-desktop-dark.png) | [原图](../../windows/select/select-disabled-desktop-dark.png) | [原图](../../android/select/select-disabled-phone-dark.png) | [原图](../../ios/select/select-disabled-phone-dark.png) | [原图](./shadcn/select/select-disabled-dark.png) |
| Select 错误 · 浅色 | [原图](../../linux/select/select-invalid-desktop-light.png) | [原图](../../windows/select/select-invalid-desktop-light.png) | [原图](../../android/select/select-invalid-phone-light.png) | [原图](../../ios/select/select-invalid-phone-light.png) | [原图](./shadcn/select/select-invalid-light.png) |
| Select 错误 · 深色 | [原图](../../linux/select/select-invalid-desktop-dark.png) | [原图](../../windows/select/select-invalid-desktop-dark.png) | [原图](../../android/select/select-invalid-phone-dark.png) | [原图](../../ios/select/select-invalid-phone-dark.png) | [原图](./shadcn/select/select-invalid-dark.png) |

iPhone 16 Pro Max 模拟器通过 Tab 聚焦空值 Input，四边出现稳定焦点环，同一输入框随后收到字符 7。浅色与深色各保存一张 1320×2868 原图，经独立复拍逐字节核对。 [浅色原图](../../ios/input/input-keyboard-focus-ring-phone-light.png) · [深色原图](../../ios/input/input-keyboard-focus-ring-phone-dark.png)

[原图来源及验收记录](./select-and-ios-input-review.json) · [上游来源记录](./shadcn/select/provenance.json) · [上游依赖锁](./shadcn/select/package-lock.json)
