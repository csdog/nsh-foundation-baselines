# Windows Sheet 入场逐帧比对

两轮在输入后、稳定展开前均捕获到同时具有移动面板和淡入效果的原始帧。两轮原始 WGC 流分别选择零起始索引 3。用完整客户区比较 RGB 通道，最大通道差大于 8 的像素计入差异。 [主分支原档](https://github.com/csdog/nsh-foundation/actions/runs/47113200089/artifacts/15725779107) · [独立复拍原档](https://github.com/csdog/nsh-foundation/actions/runs/47178123947/artifacts/15765298925)

| 阶段 | 差异像素 | 整图差异 |
| --- | ---: | ---: |
| 关闭起点 | 0 | 0.000% |
| 入场中间帧 | 1,364 / 769,972 | 0.177% |
| 稳定展开 | 0 | 0.000% |

两份归档的正式关闭比对仍保留原始失败结果，供独立追踪。 [主分支关闭报告](https://github.com/csdog/nsh-foundation/actions/runs/47113200089) · [复拍关闭报告](https://github.com/csdog/nsh-foundation/actions/runs/47178123947/artifacts/15765546554)
