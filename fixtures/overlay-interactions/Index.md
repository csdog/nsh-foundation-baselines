# Web 浮层独立夹具

[返回组件截图索引](../../Index.md)

桌面使用 480×520 画布和键盘操作。手机使用 390×844 画布和触屏。每张图保留独立夹具的完整视口。

| 用例 | 视口 | 浅色原图 | 深色原图 |
| --- | --- | --- | --- |
| Dialog 关闭按钮聚焦 | 桌面 | [浅色](./web/dialog-close-focused-desktop-light.png) | [深色](./web/dialog-close-focused-desktop-dark.png) |
| Dialog 关闭后恢复焦点 | 桌面 | [浅色](./web/dialog-focus-restored-desktop-light.png) | [深色](./web/dialog-focus-restored-desktop-dark.png) |
| Dropdown Menu 键盘打开子菜单 | 桌面 | [浅色](./web/dropdown-submenu-open-desktop-light.png) | [深色](./web/dropdown-submenu-open-desktop-dark.png) |
| Dropdown Menu 触屏打开子菜单 | 手机 | [浅色](./web/dropdown-submenu-open-phone-light.png) | [深色](./web/dropdown-submenu-open-phone-dark.png) |
| Select 菜单在触发器下方 | 桌面 | [浅色](./web/select-alignment-off-desktop-light.png) | [深色](./web/select-alignment-off-desktop-dark.png) |
| Select 菜单与选中项对齐 | 桌面 | [浅色](./web/select-alignment-on-desktop-light.png) | [深色](./web/select-alignment-on-desktop-dark.png) |

Chromium 151.0.7922.34 的两轮托管采集共验证了 12 对逐字节一致的 PNG。键盘验证覆盖 Dialog 关闭焦点恢复、Dropdown Menu 子菜单左右键和 Escape，以及 Select 选中项对齐开关。手机验证了子菜单返回后恢复父项焦点。

[源码 PR](https://github.com/csdog/nsh-foundation/pull/14) · [托管原档](https://github.com/csdog/nsh-foundation/actions/runs/46988988503/artifacts/15664735641) · [采集回执](./web/review.json)
