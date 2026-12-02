# Button 独立夹具

[返回组件截图索引](../../Index.md)

每张原图都同时显示左侧的启用按钮 `Available` 与右侧的禁用按钮 `Unavailable`。表中的「操作对象」指该阶段接收输入的按钮。每个主题先按住再释放启用按钮，然后操作禁用按钮。Linux 和 iOS 的 `Activations` 计数在启用按钮释放后从 0 变为 1。Windows 和 Android 的触发次数记录在测试回执中。

| 平台 | 原图尺寸 | 主题 | 操作对象 | 按压前 | 按住 | 释放 |
| --- | --- | --- | --- | --- | --- | --- |
| Linux | 384×480 | 浅色 | 启用 | [起点](./default-held/linux/light-before.png) | [按住](./default-held/linux/light-held.png) | [释放](./default-held/linux/light-released.png) |
| Linux | 384×480 | 浅色 | 禁用 | [起点](./default-held/linux/light-disabled-before.png) | [按住](./default-held/linux/light-disabled-held.png) | [释放](./default-held/linux/light-disabled-released.png) |
| Linux | 384×480 | 深色 | 启用 | [起点](./default-held/linux/dark-before.png) | [按住](./default-held/linux/dark-held.png) | [释放](./default-held/linux/dark-released.png) |
| Linux | 384×480 | 深色 | 禁用 | [起点](./default-held/linux/dark-disabled-before.png) | [按住](./default-held/linux/dark-disabled-held.png) | [释放](./default-held/linux/dark-disabled-released.png) |
| Windows | 384×480 | 浅色 | 启用 | [起点](./default-held/windows/light-before.png) | [按住](./default-held/windows/light-held.png) | [释放](./default-held/windows/light-released.png) |
| Windows | 384×480 | 浅色 | 禁用 | [起点](./default-held/windows/light-disabled-before.png) | [按住](./default-held/windows/light-disabled-held.png) | [释放](./default-held/windows/light-disabled-released.png) |
| Windows | 384×480 | 深色 | 启用 | [起点](./default-held/windows/dark-before.png) | [按住](./default-held/windows/dark-held.png) | [释放](./default-held/windows/dark-released.png) |
| Windows | 384×480 | 深色 | 禁用 | [起点](./default-held/windows/dark-disabled-before.png) | [按住](./default-held/windows/dark-disabled-held.png) | [释放](./default-held/windows/dark-disabled-released.png) |
| Android | 1080×2400 | 浅色 | 启用 | [起点](./default-held/android/light-before.png) | [按住](./default-held/android/light-held.png) | [释放](./default-held/android/light-released.png) |
| Android | 1080×2400 | 浅色 | 禁用 | [起点](./default-held/android/light-disabled-before.png) | [按住](./default-held/android/light-disabled-held.png) | [释放](./default-held/android/light-disabled-released.png) |
| Android | 1080×2400 | 深色 | 启用 | [起点](./default-held/android/dark-before.png) | [按住](./default-held/android/dark-held.png) | [释放](./default-held/android/dark-released.png) |
| Android | 1080×2400 | 深色 | 禁用 | [起点](./default-held/android/dark-disabled-before.png) | [按住](./default-held/android/dark-disabled-held.png) | [释放](./default-held/android/dark-disabled-released.png) |
| iOS | 1320×2868 | 浅色 | 启用 | [起点](./default-held/ios/light-before.png) | [按住](./default-held/ios/light-held.png) | [释放](./default-held/ios/light-released.png) |
| iOS | 1320×2868 | 浅色 | 禁用 | [起点](./default-held/ios/light-disabled-before.png) | [按住](./default-held/ios/light-disabled-held.png) | [释放](./default-held/ios/light-disabled-released.png) |
| iOS | 1320×2868 | 深色 | 启用 | [起点](./default-held/ios/dark-before.png) | [按住](./default-held/ios/dark-held.png) | [释放](./default-held/ios/dark-released.png) |
| iOS | 1320×2868 | 深色 | 禁用 | [起点](./default-held/ios/dark-disabled-before.png) | [按住](./default-held/ios/dark-disabled-held.png) | [释放](./default-held/ios/dark-disabled-released.png) |

Linux 两轮原图全部逐字节一致。启用按钮按住时下移 1 像素，释放后复位并触发一次。禁用按钮保持原位置，未新增触发。 [Linux 复拍证据](https://github.com/csdog/nsh-foundation/actions/runs/46836575501/artifacts/15583254032)

Windows 两轮选择的 12 张原图逐字节一致。鼠标回执与 QPC 确认按住时下移 1 像素、释放后复位并触发一次。禁用态未移动或触发。 [同构建两轮实拍及 QPC 回执](https://github.com/csdog/nsh-foundation/actions/runs/46861277366/artifacts/15597015933)

Android 两轮的 16 张窗口原图逐字节一致。启用态按住下移 3 物理像素，释放后复位并触发一次。禁用态保持原位。 [两轮原图及触点](https://github.com/csdog/nsh-foundation/actions/runs/46861277367/artifacts/15594363189)

iOS 两轮 12 张原图逐字节一致。两种主题中，启用按钮按住下移 3 物理像素，释放后回到起点。按压前与释放图之间只有下方计数区的像素变化。禁用按钮三个阶段均保持两个按钮的位置和计数 `Activations 1`，因此这些整张夹具图与启用按钮释放图逐字节相同。 [iOS 同构建两轮实拍](https://github.com/csdog/nsh-foundation/actions/runs/46862039056/artifacts/15597233967)
