# Web 表单独立夹具

[返回表单索引](../Index.md)

桌面视口为 384×480，手机视口为 390×844。两种视口都覆盖深浅主题。
桌面验证键盘操作。手机使用 Chromium 触屏和输入验证，包含狭窄视口下的联合表单。
两次独立 Chromium 会话用同一个已核验的归档包采集，32 对原始 PNG 逐字节一致。

| 视口 | 用例 | 浅色原图 | 深色原图 |
| --- | --- | --- | --- |
| 桌面 | Checkbox 键盘焦点 | [浅色](./checkbox-focused-desktop-light.png) | [深色](./checkbox-focused-desktop-dark.png) |
| 桌面 | Checkbox 已选 | [浅色](./checkbox-checked-desktop-light.png) | [深色](./checkbox-checked-desktop-dark.png) |
| 桌面 | Input 空值键盘焦点 | [浅色](./input-focused-desktop-light.png) | [深色](./input-focused-desktop-dark.png) |
| 桌面 | Input 禁用 | [浅色](./input-disabled-desktop-light.png) | [深色](./input-disabled-desktop-dark.png) |
| 桌面 | Input 校验错误 | [浅色](./input-error-desktop-light.png) | [深色](./input-error-desktop-dark.png) |
| 桌面 | Input 校验通过 | [浅色](./input-value-desktop-light.png) | [深色](./input-value-desktop-dark.png) |
| 桌面 | Select 键盘焦点 | [浅色](./select-focused-desktop-light.png) | [深色](./select-focused-desktop-dark.png) |
| 桌面 | Select 展开 | [浅色](./select-open-desktop-light.png) | [深色](./select-open-desktop-dark.png) |
| 桌面 | Select 已选 | [浅色](./select-selected-desktop-light.png) | [深色](./select-selected-desktop-dark.png) |
| 手机 | Checkbox 已选 | [浅色](./checkbox-checked-phone-light.png) | [深色](./checkbox-checked-phone-dark.png) |
| 手机 | Input 禁用 | [浅色](./input-disabled-phone-light.png) | [深色](./input-disabled-phone-dark.png) |
| 手机 | Input 校验错误 | [浅色](./input-error-phone-light.png) | [深色](./input-error-phone-dark.png) |
| 手机 | Input 校验通过 | [浅色](./input-value-phone-light.png) | [深色](./input-value-phone-dark.png) |
| 手机 | Select 触屏展开 | [浅色](./select-open-phone-light.png) | [深色](./select-open-phone-dark.png) |
| 手机 | Select 触屏选择后收起 | [浅色](./select-selected-phone-light.png) | [深色](./select-selected-phone-dark.png) |
| 手机 | Checkbox 与 Input 窄屏表单 | [浅色](./narrow-form-phone-light.png) | [深色](./narrow-form-phone-dark.png) |

采集固定 Chromium 151.0.7922.34 和 `--disable-partial-raster`，保留首轮原图、两轮哈希和控件边界。
[采集作业](https://github.com/csdog/nsh-foundation/actions/runs/46964604070/job/143761886543) · [两轮原始产物](https://github.com/csdog/nsh-foundation/actions/runs/46964604070/artifacts/15650332785) · [逐图凭据](./review.json)

源码 PR 的 Web 静态与五端动画门禁通过。合并源码 `4279f06` 与审核树一致。
[源码 PR](https://github.com/csdog/nsh-foundation/pull/13) · [五端验收](https://github.com/csdog/nsh-foundation/actions/runs/46965042443/attempts/2)
