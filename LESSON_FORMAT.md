# 新增和维护课程

用仓库里的二分查找作为可运行范例。先对照 [binary.algo](algo-library/src/main/resources/lessons/binary.algo)、[binary.cpp](algo-library/src/main/resources/cpp/binary.cpp)、[binary.py](algo-library/src/main/resources/python/binary.py) 与 [导出逻辑](algo-library/src/main/java/cn/algostudio/library/Catalog.java)。在界面里打开“二分查找”，输入默认数据，第 7 步读到 `mid = 1`，在 Java 第 8 行、C++ 第 9 行、Python 第 5 行。改动源代码后，先检查事件还能否指向正确的表达式。

## 同一个 ID 对应三种语言

`algo-library/src/main/resources/` 下的 `lessons/<id>.algo`、`cpp/<id>.cpp` 和 `python/<id>.py` 使用同一 ID，限小写字母、数字、连字符，UTF-8。一个算法可以出现在多个专题。新算法通常可以直接使用已有结构和操作。不要改缓存里生成的 `L_*.java` 和 `lessons.cpp`。

### 1. 定义问题和契约

`.algo` 在单独一行的 `%%` 前为元数据，每行在第一个等号处拆开。多个 `case` 按文件顺序保留，首个案例是默认输入。其余键各一次。普通文本中的 `\n` 表示换行。Java 的 `template` 字段若要在生成的源码中保留字符或字符串内的 `\n`，在课件内写为 `\\n`。例如 `comments-flat.algo` 中的行分隔符就用这种形式。`run` 字段保留原始 Java 片段。

| 字段 | 如何填写 |
|---|---|
| `name`、`topics`、`difficulty` | 中文名、半角逗号分隔的专题、难度 1/2/3。专题选用 [Sidebar.GROUPS](algo-desktop/src/main/java/cn/algostudio/desktop/Sidebar.java) 的现有名称 |
| `lc`、`slug` | 核实题号与地址。相近题要在 [Problem.of](algo-library/src/main/java/cn/algostudio/library/Problem.java) 中标为相关练习。没有直接原题的结构课可使用 `lc=0` 和空 slug，必须为它另选一个已核实的相关练习。热题归属依据 `hot100.tsv`，不能仅凭名称添加 |
| `scene`、`format`、`pre` | 具体问题、每行输入格式与输出、前置知识。说明合法范围、下标、空值和多解时的顺序 |
| `idea`、`proof`、`vars`、`invariant` | 给出选择理由、维护的变量、每次循环或每层递归保持的性质。写清初始化、推进、终止 |
| `time`、`space` | 给出量级及由来，明确是否包含返回值、递归栈或预处理 |
| `boundary`、`mistakes`、`pitch` | 边界、常见错误、面试时可以复述的思路 |
| `template` | 可以单独练习的精简 Java 方法和必要的辅助定义。保留相同的输入输出接口 |
| `case` | 至少三个有预期结果的例子，覆盖正常、边界、易错分支。竖线分隔输入行，`=>` 后是期望输出，空字符串写 `""` |
| `run` | Java 中 `Object solve(In in, Solution s) throws Exception` 的方法体，单行，须明确返回值。此行按 Java 源码处理 |

二分查找文件中的真实案例节选如下。

~~~text
case=1 2 2 2 4 6 8|2 => 1
case=[]|2 => -1
case=3|1 => -1
case=2 2|9 => -1
case=-2147483648 0 2147483647|2147483647 => 2
case=1 3 7|2 => -1
~~~

Java [In](algo-library/src/main/resources/In.java.txt)、C++ [io.hpp](algo-library/src/main/resources/cpp/io.hpp) 与 Python [io.py](algo-library/src/main/resources/python/io.py) 处理输入。`ints()` 读一行整数，`num()` 读单个整数，`line()` 读一行字符串，`words()` 分词，`grid()` 读分号分行的整数矩阵，`chars()` 读字符矩阵。必要时用 `check`、`range` 和课内检查约束总量、取值和组合数。输出用 Java 深层数组的文本格式，C++ 和 Python 对应使用 `render`。检查三端同样处理溢出、无解、重复值和越界。Java ACM 入口使用 BufferedReader、StringTokenizer 和 PrintWriter。

“思路”与独立练习包共享这组字段。以 [删除一项的窗口解法](algo-library/src/main/resources/lessons/delete-one-window.algo) 为例，`pre` 解释为什么全为一的输入仍要删除一项，`vars` 指明 `zeros`、`left`、`right` 和 `best` 的含义，`pitch` 用口语说明怎样调整窗口。写 `scene` 时给出能动手验证的练习。请在三份代码中检查变量名。不同语言的名字或存储方法有差别时，在相应的语言说明中单独解释。

### 2. 编写 Java 主体并记录事件

`%%` 下是 `class Solution` 内的成员。导入和类声明占 4 行，第一个可见行是第 5 行，空行也计数。导出时分离行末 `// 中文说明`，避免在可见字符串中直接写 `//`。ACM 入口追加在后面，算法行号保持不变。

[weaveLessons](algo-library/build.gradle.kts) 将下面的采集语句放入实际执行的 Java 类，同时将它们从可见代码中移除。

- `//>` 绑定上一条可见行。改写数组、移动指针、更新变量后，先更新结构，再提交拥有同一份状态的事件。
- `//<` 绑定下一条可见行。适于分支判断、返回前的解释和退出栈帧。避免插在没有花括号的 `if` 或循环头与单条语句之间。
- `//> @while (left < right) {@` 将事件指向前面已经出现的同名语句。使用去掉行末注解和两端空白后的完整文本。重复的锚点就近取上方最后一条。
- 每行独立采集。不要把探针拆成普通可见语句。不要只在探针中更新算法本身所依赖的变量，否则展示、导出与实际计算会分离。

这里是二分查找移动左端点时的源码和记录语句。`left` 已完成赋值，预测题的答案来自本次执行。

~~~java
left = mid + 1; // 中点已经分类，下次要跳过它
//> t.ptr("left",left,"mid",mid,"right",right).range(left,right).focus().var("left",left).quiz("left 将移到哪个下标？",left,"跳过已确认的 mid，下一个候选从 mid + 1 开始。").step(MOVE_POINTER,"left = mid + 1 = "+left+"。未分类区间缩至 ["+left+", "+right+")。");
~~~

| [TraceBuilder](algo-engine/src/main/java/cn/algostudio/engine/TraceBuilder.java) | 约定 |
|---|---|
| `row(name, kind, data)`、`use(name)`、`remove(name)` | 新建或替换一行、切回某行、移除组件。可选数组、字符串、栈、队列、堆、哈希、DP、路径、结果等。替换该行后重新设置指针和强调项 |
| `ptr`、`range`、`focus`、`done`、`deps`、`swap` | 指针名称与下标成对，区间左闭右开。`deps` 指向首个强调项，`swap` 记录这次交换的两个下标。下标 n 可表示末尾外的边界 |
| `grid`、`path` | 二维表格依赖和回溯路径按照 `r * cols + c` 编号，首行首列编号从零开始 |
| `network` | 传入节点、边和指针。用稳定的节点 ID 表达同一个对象，树边用 L/R。链表接线要保留中间形态和暂未接回的节点 |
| `vars`、`var`、`step` | 替换变量集合、更新单个变量和提交事件。`step` 附带变量对时替换当前变量集。建议用 START 展示输入，最终 OUTPUT 由框架根据真实返回值追加 |
| `quiz` | 绑定下一次提交的事件，在展示该步之前作答。问题、答案、说明都要适配自定义输入 |
| `tree`、`enter`、`leave` | 开启递归树、压入调用、弹出并留下返回值。进入和退出须配对记录 ENTER_FUNCTION、RETURN_FUNCTION。参见 [组合](algo-library/src/main/resources/lessons/combine.algo) |
| `count` | 补充比较和访问计数。常规 COMPARE、READ、WRITE、SWAP、ENTER_FUNCTION、UPDATE_DP 已计相应动作。新增时避免重复计入 |

### 3. 对齐 GNU C++20

`cpp/<id>.cpp` 第一段包含完整的 `class Solution` 和辅助定义。框架先输出头文件、命名空间和空行，首行类声明在第 4 行。行尾 `// @8` 表明该行承接 Java 的第 8 行。`// @8,9 说明` 可将多条语义归到一个 C++ 表达式。行号依据 Java **显示源码**，包括调用栈、返回帧的来源。没有显式注释时可沿用经过转换的共用说明。遇到所有权、迭代器失效、复制或容器差异，补充 C++ 专属行注释和 [Guide](algo-library/src/main/java/cn/algostudio/library/CppCatalog.java) 内容。

第二段为 `auto solve(In& in, Solution& s)` 的方法体。第二个 `%%` 后可选第三段作为精简模板。省略时从完整实现生成保留接口的简版。来自二分查找的适配段为

~~~cpp
auto a = in.ints();
in.check(is_sorted(a.begin(), a.end()), "二分查找需要非递减数组");
return s.search(a, in.num());
~~~

C++ 的原生结果必须与共用语义模型完全匹配。模型提供中间事件，源码位置通过显式映射转换。若两份实现的分支顺序不同，需要先对齐算法和数据顺序，不能用相同最终结果掩盖不同过程。定位编译器实际停顿点使用代码实验室的 GDB。

### 4. 为同一算法编写 Python 3.14

在 `python/<id>.py` 写两段代码，中间用一行 `# %%` 分隔。第一段是可直接使用的题解。第一行即显示行 1，包含必要的导入和辅助定义。每个非空行的结尾留两个空格，再写 `# @8`，表示该句承接 Java 显示行 8。允许 `# @8,9` 合并动作。一个 Java 行只能指定一个目标行。独立的 Python 辅助语句用 `# @- 中文说明`。需要覆盖默认说明时，在映射后加空格和说明。锚点会从可见代码中移除。

~~~python
class Solution:  # @4 把解法和辅助方法放在同一类中。
    def search(self, nums: list[int], target: int) -> int:  # @5
        left, right = 0, len(nums)  # @6
        while left < right:  # @7
            mid = left + (right - left) // 2  # @8
            if nums[mid] < target:  # @9
                left = mid + 1  # @10
            else:  # @11
                right = mid  # @12
        return left if left < len(nums) and nums[left] == target else -1  # @15
# %%
def solve(data, s):
    a = data.ints()
    for i in range(1, len(a)):
        data.check(a[i - 1] <= a[i], '二分查找要求数组按非递减顺序排列。')
    return s.search(a, data.num())
~~~

第二段只负责读取、约束检查和调用。直接调用 `data` 的输入方法，使 [PythonCatalog](algo-library/src/main/java/cn/algostudio/library/PythonCatalog.java) 能选出所需的标准输入函数并生成 ACM 入口与精简模板。要注意负数的整除和取余、字符串索引单位、整数范围、字典顺序、并列时的选择和递归深度。行内差异放在 Python 源码注释里。思路、易错点或复杂度不同时，在 [Python 讲解表](algo-library/src/main/resources/python/guide.tsv) 依次填入课例 ID、字段名和完整文字，用制表符分隔。保留树输入字符串 `null` 与运行时 `None` 的区别。练习包会把 C++、Python 与基础说明不同的内容单列。

### 5. 测试和发布

新增 CodeTop 连续段后先运行 `python3 -B tools/cloud-check.py --write-index`，将生成的 `tools/installer/catalog.properties` 与本批课件一并审核。清单中的文件序列和数量供桌面端、测试和安装包脚本共同读取。常规检查只需 `python3 -B tools/cloud-check.py`，清单和实际内容有差异就会报错。测试同时将每一条记录与日期快照比对。


1. 在 [RandomInputs](algo-library/src/main/java/cn/algostudio/library/RandomInputs.java) 添加合法随机数据。为不同于被测算法的参考解法写断言。检查空输入、整数边界、错误输入和多解排序。需要独立操作栏时再为 InputDock 添加操作定义。
2. 查看 [测试目录](algo-library/src/test/java/cn/algostudio/library)。AllLessonsTest 检查结果和历史一致性。CppCourseTest、CppParityTest、CppTeachingAuditTest 检查 C++ 可见行、程序、模板和讲解。PythonCourseTest 和 PythonParityTest 检查 Python 源码、边界输入、模板与实际执行结果。若新增课程改变了发布时的数量断言，逐项核对后再更新。
3. 用完整构建运行三个语言版本、全部独立样例和画布审计。人工检查首屏、关键事件、断点、切换语言、逆向拖动、默认和极限输入。重点看节点身份、指针合法位置和源码滚动，行号存在并不能证明解释正确。
4. 重新生成 [覆盖表](ALGORITHM_COVERAGE.md) 和练习包。构建命令及独立编译核验见 [README](README.md) 和 [测试报告](TEST_REPORT.md)。

## 同一题收录多种解法

以 [反转链表 II](algo-library/src/main/resources/lessons/reverse-between.algo) 为例，区间头插、逐边反转、辅助栈各自有不同的课例 ID。它们共享题目链接、计数与排名，演示独立运行各自的算法。

1. 为新方法编写对应的 `.algo`、`.cpp`、`.py`，匹配原题的输入输出约定。保留旧 ID，使既有记录可继续打开。每种方法都要说明关键变量、不变量、复杂度、边界和常见错误。若枚举版本承受不了大输入，在格式和校验中写明上限。
2. 题目表按名次分段，依次为 [1 至 100](algo-library/src/main/resources/codetop100.tsv)、[101 至 300](algo-library/src/main/resources/codetop101-300.tsv)、[301 至 500](algo-library/src/main/resources/codetop301-500.tsv) 和[后续每十题一段的表格](docs/EXPANSION.md)。题目表与 [解法表](algo-library/src/main/resources/solutions.tsv) 使用 UTF-8、制表符分隔、无表头。前者每行依次为名次、CodeTop 题号、难度 1 至 3、出现次数、原课例 ID、首选 ID、题名、首选方法分类、新增标志 0 或 1、推荐理由、榜单原题名。题目改名时保留快照原名供搜索。后者每行是名次、课例 ID、方法名。每题第一项必须与首选 ID 一致。频度只存一次。
3. 核对 [题单契约](algo-library/src/test/java/cn/algostudio/library/CodeTopTest.java) 和 [跨解法回归](algo-library/src/test/java/cn/algostudio/library/SolutionComparisonTest.java)。可合法乱序的结果只对无序层归一化，保留重复数和路径内部的次序。峰值按邻接关系判断，随机抽样按接受域计数。先检查切换解法能复用已运行输入，再检查切语言仍落在同一教学步。
4. 若要更新榜单，同时更新 `CodeTop.DATE`、题目表和按名次关联的解法，复核同频排序、旧题号别名、相关练习链接、覆盖率和题目数。重建覆盖清单和练习包。用 `python -X utf8 -B tools/codetop-guide.py` 生成[按最优解分类的题单](docs/CODETOP.md)，加 `--check` 可只核对、不写文件。随解法总数调整打包自检、发行审计和连续播放的数量校验，执行 `tools/continuity.ps1 -CodeTop`。

## 题面与总榜频度

- [题面表](algo-library/src/main/resources/questions.tsv) 采用 UTF-8，无表头，每个课例一行，按制表符分为 ID、中文题意、演示约束和第一组示例解释。不要把输入输出另抄一遍。它们取自当前课件的 `format` 和 `case`。同题解法可以共享题意，但要逐项核对输入上限、合法的答案顺序和首例内容。
- [扩展频度表](algo-library/src/main/resources/codetop-extra.tsv) 只列不在全榜解法表中的课例。依次为 ID、关系、CodeTop 题号、名次、出现次数、榜单题名。`DIRECT` 表示相同任务，`RELATED` 表示所列频度属于关联练习。`UNLISTED` 保留检索题号，末三列填 `-`。不要将缺失记录记成 0。同一题的多个解法可以共用榜单记录。
- 核对补充题 4、5、6 时分别查手撕快排、归并和堆排序。并查集的边列表对应 323，注意区分使用邻接矩阵的 547。更新日期前检查所有引用的题号、名次与频度，包含同名旧题和链接变化。
- [代码随想录文章索引](algo-library/src/main/resources/tutorials.tsv) 每行依次是课例 ID、类型（`PROBLEM` 同题、`TOPIC` 知识点、`RELATED` 关联题）、短标题和相对官网的文章路径。共享讲解只需在首选解上登记，各解法可以单独覆盖。录入前先打开文章，核对实际题意和页内标题。只收录 `https://programmercarl.com` 的 `/algo/` 和 `/hot100/` 文章，路径不带查询参数，中文页内标题原样存放。更新 [TutorialTest](algo-library/src/test/java/cn/algostudio/library/TutorialTest.java) 及发行文件校验的覆盖数。
- 完成 `:algo-library:courseRelease` 后运行 `python -X utf8 -B tools/question-guide.py`，从练习包重建[题目索引](docs/QUESTIONS.md)。加 `--check` 可以只检查。运行 [QuestionTest](algo-library/src/test/java/cn/algostudio/library/QuestionTest.java) 和 `tools/continuity.ps1 -RankSearch` 检查题面与标签。
