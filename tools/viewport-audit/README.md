# 代码高亮的首次布局检查

在 Windows 上用便携版或已安装版本自带的 JavaFX 和编译器运行。脚本在离屏场景里创建真实的代码编辑器，不打开用户的学习档案，也不修改剪贴板。

从源码根目录执行以下命令。默认检查 `dist\AlgoStudio`，也可以指定安装目录。

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\tools\viewport-audit\audit.ps1
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\tools\viewport-audit\audit.ps1 -AppDir "$env:LOCALAPPDATA\Programs\AlgoStudio" -Mode Python
```

| `-Mode` | 检查内容 |
| --- | --- |
| `All` | 默认。先跑定向用例，再分别检查 Java、C++ 和 Python |
| `Focused` | 6 个解法、10 种初始尺寸、3 种尺寸变化序列。使用固定种子 812312，重现 Java 与 C++ 在折行、跨屏和边缘滚动时的 9,258 次高亮。此模式也能在 1.1.0 上复现旧问题 |
| `Languages` | 逐个检查所有解法的第一组样例，包含连续停留在同一行的每一步，每份源码再追加 5 次定位 |
| `Java`、`Cpp`、`Python` | 只做指定语言的全库检查 |

每次调用在 `build/viewport-audit-<随机标识>/` 写入按语言或定向用例分开的 TSV 文件。每种语言的定位次数为所有课例首个样例的总步数加上课例数的五倍。全库检查改变编辑器宽高，轮换三种主题、10 到 30 像素字号、自动换行、行内讲解及 Solution 与 ACM 源码。

## 怎样读报告

每条记录对应一次高亮。先指定目标行，再调整编辑器尺寸，执行一次 CSS 和布局，立即核对编辑器光标、当前段落样式、行号槽和实际可见边界。表中的 `sample_step`、`line` 都从 1 开始，`width`、`height` 是代码区实测尺寸，`top` 和 `bottom` 是高亮段落在代码区内的位置。

- `PASS` 表示整段可见。若折行后整段比当前视口更高，只有首行贴在顶部才通过，记为 `TALL_TOP`。
- `STATE` 或 `GUTTER` 表示光标、段落样式或行号槽没有跟上目标。
- `MISSING` 或 `OFFSCREEN` 表示目标尚未进入视口或只露出很少的像素。`CROPPED` 表示当前行没有正确对齐或本可完整显示却被裁切。

遇到失败时保留首次测量并以非零退出码结束该组。旧版本中个别失败步骤会在记录结果后重新定位，以减少对后续步骤的影响。这不会把失败改成通过。

本工具专门检查源码定位。它使用内置样例的教学事件与各语言行号表，单独控制编辑器布局。真实时钟播放、画布动画和语言切换由 [continuity.ps1](../continuity.ps1) 检查，三种语言程序的实际运行结果由课程测试验证。

## 核对并归档

在与测试程序相同版本的源码根目录运行，目录名替换成审查时实际输出的路径。

~~~bash
python -B tools/viewport-audit/reports.py build/viewport-audit-实际目录
~~~

工具对照每个样例的三语言高亮行、定向用例的固定序列及每份源码的五次额外定位，并根据代码区实测边界复核结果。在四份记录均通过后，更新 [视口汇总](../../docs/reports/viewport.tsv) 和 [原始记录](../../docs/reports/viewport-events.zip)，保留旧版本的记录。完整的 `tools/check-reports.py` 也会重新核验归档。仅核对原生停靠点时使用 `--native-only`。
