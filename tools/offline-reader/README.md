# AlgoStudio 离线互动课件

在支持 DecompressionStream 的新版 Edge、Chrome、Firefox 或 Safari 中打开 **AlgoStudio-Reader.html** 即可。页面将 2026 年 12 月 29 日的 CodeTop 快照、三种语言的代码、图解、预测题和样例嵌入一个文件。只有点击力扣或代码随想录外链时才需要联网。若聊天窗口只显示文本或空白，请先把文件保存到本地，再用浏览器打开。

- 按 `/` 搜索。试用 `ct1` 查看滑动窗口，`ct641` 查看动态规划，`ct1160` 查看多叉树。输入 `#307` 可按力扣题号比较树状数组与线段树。也可搜索 `SQL`。
- 地址末尾可以写名次或课例 ID。比如 `AlgoStudio-Reader.html#ct1160` 打开第 1160 名的首选解法，`AlgoStudio-Reader.html#ct1160-levels` 打开同题的双队列解法。切换方法后可在地址栏复制当前地址。另一个人需要有相同的 HTML 文件，并把 `#` 和后面的内容接到自己文件的地址上。地址不包含学习记录或当前步号。
- 在“图解”中单步或连续播放，左右方向键切换步骤，空格播放或暂停。按“定位”返回当前元素，点选图中的节点、长数值或指针可查看完整文字。切换 Java、C++、Python 时保留当前步骤。
- “预测下一步”先停在问题所对应的事件之前。第一步就有提问时会遮住背景并显示输入。数字题可直接回车，判断题可选择“是”或“否”。答题后可查看原因和对应图解。844 组样例没有预测题，每种解法均有其他可预测的样例。页面不记录学习进度。
- 图解来自 1.3.0 全榜开发版的内置输入和实际教学事件。变量栏展示课堂摘要。需要运行自己的输入、调整画布、保存笔记或使用调试器时请使用 Windows 桌面程序。独立代码、模板、标准输入输出和用例在配套练习包中。

## 重新导出

在可信源码上使用 JDK 21、Python 3.11 或更高版本和随项目提供的 Gradle Wrapper。首次编译需要下载项目已有的依赖。生成工具会运行课件中的 Java 算法，在系统临时目录中写入教学记录，生成后清理临时目录。无需用户学习数据库。

在项目根目录执行下列命令。示例使用同版本的 `dist/AlgoStudio-Exercises.zip`，可替换为完整练习包的实际路径。练习包由 [Windows 完整构建](../../README.md)导出。新输出文件不能与现有文件重名。

~~~bash
./gradlew --no-daemon :algo-library:classes :algo-storage:classes
python3 -X utf8 -B tools/check-reports.py --native-only
python3 -X utf8 -B tools/offline-reader/build.py . dist/AlgoStudio-Exercises.zip build/AlgoStudio-Reader.html
~~~

在 Windows 上使用 `.\gradlew.bat` 和 `python`。工具读取 Gradle 缓存中已有的 Gson 2.12.1，使用自定义依赖目录时可加 `--gson` 指向同版 JAR。请保留 Python 的断言检查。

导出器按课例重建 Java 教学事件和变量，使用项目现有映射提取三语言行号。每一步和三语言调试归档的教学索引比对。逐份核对练习包中的 7,410 份解题代码、12,921 组输入输出和 42 份 SQL，检查 698 个教程入口。BoardData.java 按样例存储图形数据、文字和提问，每 128 步保存一份可直接定位的完整图形状态，其余步骤记录变化。浏览器按需读取记录，最多缓存四道题的正文和两种方法的图解。Python 或压缩库版本差异可能导致压缩字节不同。

## 核对同题解法

在项目根目录运行 `python3 -B tools/offline-reader/pairs.py build/AlgoStudio-Reader.html`，按输入文本配对解法，检查[对照练习](../../docs/METHOD_PRACTICE.md)使用的[样例索引](../../docs/reports/portable/method-pairs.tsv)。脚本按教学动作和变量摘要寻找差异，忽略各解法自己的行号。它还核对五道练习在指定步号的动作和变量，以及四道允许不同答案的具体样例序号。需要刷新索引时加 `--write` 并复核示例步号。

## 验证离线文件

在本工具目录 `tools/offline-reader` 运行以下命令。第一项只需 Node.js，后三项使用 Playwright 和 Chromium，可用环境变量 `CHROMIUM_EXECUTABLE` 指定现有 Chromium 的路径。浏览器测试在空白离线上下文中渲染传入的 HTML，发现网络请求就报错。测试复制操作时使用内存替身。

~~~bash
node board-test.js ../../build/AlgoStudio-Reader.html
node test.js ../../build/AlgoStudio-Reader.html
node every.js ../../build/AlgoStudio-Reader.html
node visual-test.js ../../build/AlgoStudio-Reader.html
~~~

1. 将 940,142 步的解码结果与 Java 编码器记录的逐样例 SHA-256 比对。检查 322,610 个提问点、图形节点、边和节点边框重叠。图中的连线允许交叉。
2. 在 14 种屏幕宽度下检查筛选、SQL、变速、定位、语言切换与复制。
3. 逐题读取全部源码和输入输出，检查题面、讲解、证明、参考文章、SQL 和逐步行号。每份解题代码的首个样例各定位首、中、末三步，共 22,230 个位置。
4. 检查答题、取消、键盘操作、三语言高亮、快速切换、长样例和 14 种布局，逐一核对 2,470 个课例首个样例的首、中、末图解，共 7,410 个位置。附加 `--quick` 可跳过最后的逐课遍历。

本工具的源码与桌面程序同库维护。Windows 安装程序不安装此工具。内容计数和版本检查固定于本次快照，更新题单时请同步更新页面、导出器和测试的基准数据。
