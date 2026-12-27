# AlgoStudio 算法实验室

**Windows 11 x64　·　Java 21 与 C++20　·　中文离线学习　·　v1.0.1**

**[下载安装程序 EXE](https://github.com/AsyncEchoX/AlgoStudio-Desktop/releases/download/v1.0.1/AlgoStudio-Setup-1.0.1-x64.exe)**　|　[免安装版 ZIP](https://github.com/AsyncEchoX/AlgoStudio-Desktop/releases/download/v1.0.1/AlgoStudio-Windows-x64.zip)　|　[校验值](https://github.com/AsyncEchoX/AlgoStudio-Desktop/releases/download/v1.0.1/SHA256SUMS.txt)　|　[版本记录](https://github.com/AsyncEchoX/AlgoStudio-Desktop/releases)

从一个可以暂停的算法开始。观察这一步改了什么，沿源码回到判断条件，换一组输入预测结果，再关掉答案独立写一遍。应用包含 168 个独立课例、844 组内置样例、12 个标杆案例和 9 组同屏对比。力扣热题 100 的题号、题名和课程对应关系见 [算法覆盖清单](ALGORITHM_COVERAGE.md)。

[使用指南](USER_GUIDE.md)　·　[截图与视频时间点](docs/screenshots/README.md)　·　[代码实验室](algo-debugger/DEBUGGER.md)　·　[测试报告](TEST_REPORT.md)　·　[已知边界](KNOWN_ISSUES.md)

![Java 二分查找。中点移到下标 3，右界停在数组外，执行行与说明同步](docs/screenshots/binary.png)

## 安装与更新

1. 在 [v1.0.1 发布页](https://github.com/AsyncEchoX/AlgoStudio-Desktop/releases/tag/v1.0.1) 的 **Assets** 里选择安装程序或免安装版。普通用户推荐 EXE。GitHub 自动生成的 Source code 压缩包供开发者使用。建议系统盘至少保留 2 GB 空间。
2. 下载同一版本的 `SHA256SUMS.txt`，按下方方法核对。安装程序未做代码签名，Windows 可能显示未知发布者。若来源或校验值存疑，请停止运行并重新核对。
3. **安装版**　双击 `AlgoStudio-Setup-1.0.1-x64.exe`，点「安装」或「更新」，完成后点「启动」。安装在当前用户的 `%LOCALAPPDATA%\Programs\AlgoStudio`，在桌面和开始菜单创建快捷方式，不需要管理员权限。
4. **免安装版**　完整解压 `AlgoStudio-Windows-x64.zip` 至新目录，双击其中的 `AlgoStudio\AlgoStudio.exe` 或 `launch.cmd`。保持目录结构完整。两种发行方式提供相同课程和运行环境。

### 核对下载

在下载目录打开 PowerShell，计算所选文件的 SHA-256，与清单中对应文件名左边的 64 个十六进制字符比较。字母大小写可以不同。

~~~powershell
Get-FileHash -Algorithm SHA256 -LiteralPath .\AlgoStudio-Setup-1.0.1-x64.exe
Get-Content -LiteralPath .\SHA256SUMS.txt
~~~

### 旧版、学习记录与卸载

- **升级**　按 Ctrl+S 保存，建议从右上角「…」另存 JSON 备份。结束调试、关闭旧窗口，再启动新版安装程序。程序先解压并校验全部文件，再替换已识别的安装目录。旧程序保留在同级的 `AlgoStudio.previous-日期-时间-编号` 中。确认新版正常后可自行清理旧程序副本。使用便携版时请单独解压新目录。
- **迁移**　同一 Windows 用户的两个发行版本共用学习记录。请避免同时打开多个工作区修改记录。换电脑时在新电脑上通过「… → 从 JSON 恢复」导入。备份含明文笔记与源码，请保存在私人位置。
- **卸载**　从 Windows「设置 → 应用 → 安装的应用」寻找 AlgoStudio，或双击安装目录的 `Uninstall.exe`。卸载会保留学习记录和旧版副本，按清单移除未修改的程序文件。便携版关闭后直接移除其解压目录。

### 运行环境与数据

- 保留同级的 `app`、`runtime` 和 `cpp`。Java 运行时、编译器、JDI、GCC、GDB 和课程原生程序都在包内。使用便携版无需另装 JDK 或配置环境变量。
- 不需要账户、API、云端数据库或本地服务器。算法、动画、实验室、复习与备份可离线使用。打开题目网页时会调用系统浏览器。
- 本地学习数据保存在 `%LOCALAPPDATA%\AlgoStudio\learning.db`。迁移或更新前，从右上角“…”导出 JSON 备份，并关闭程序。
- **只运行可信的本地代码。** 自由编程和默写模式会真正编译并执行程序。子进程具备当前用户的文件与网络权限，资源限制无法隔离恶意程序。

## 第一次练习

1. 默认课是二分查找。按两次 → 读出 `mid = 3`。此时 `nums[3]` 已经等于 2，先想一想为什么还要向左找。按空格播放，最终找到第一次出现的下标 1。
2. 从头播放到第 7 步。点**右侧代码栏里 Solution 左边的 Java**，选择 C++。同一个中点计算在两种语言中分别是第 8 行和第 9 行。对照步号、变量和指针，按 → 继续。Solution 菜单可切换 ACM。
3. 点行号设置断点。F9 定位下一断点，拖动底部时间轴回看。单击“预测模式”先猜下一步，切到“默写模式”独立提交本地样例。
4. 在画布空白处按住鼠标拖动，滚轮缩放，双击空白复位。图的节点还可以单独拖动。F11 进入演示布局。右上角可选黑色、白色和米色。
5. 按 Ctrl+F 搜“单链表操作”。打开“输入数据”，输入下列两行。先看新节点如何连接后继，再看前驱何时改指向。拖回改指针前一帧，检查节点 20 在哪一步仍可访问。

~~~text
10 20 30
insert 1 42
~~~

![组合在米色主题下执行 C++ 代码。path、递归树和调用栈同时可见](docs/screenshots/cpp-combine.png)

## v1.0.1 更新

- 切换 Java 与 C++ 时立即把高亮移到同一步的目标语句。保留画布位置、缩放、拖动后的图节点和预测作答。播放中切换会按当前速度继续，遇到目标语言在本步设置的断点会停下。
- 代码面板第一次排版时就定位到执行行。短窗口开启自动换行时优先显示目标行，减少先看到文件开头、再跳到执行位置的闪动。[逐课切换记录](docs/reports/language-switches.tsv) 包含 168 门课的双向验证。
- 修正零钱兑换、无重叠区间和红黑树的分支高亮，补入真实执行顺序和快速来回切换的回归测试。详情见 [逐行核对结果](TEST_REPORT.md)。
- 修复英文 Windows 上 Java 中文入口类名被替换成问号的问题。覆盖中文包名、嵌套类、重复运行与 JDI 源码断点。
- 增加 Windows 当前用户安装、更新、旧版留存和卸载功能。保留免安装压缩包，移除调试器不需要的 Python 标准库测试数据。

## 选择合适的练习方式

| 想弄清的问题 | 可以尝试的操作 |
|---|---|
| 为什么扫描到这里才加一次跳数 | 打开“跳跃游戏 II”，在画布“…”勾选“在判断层末时暂停”。用 `2 3 1 1 4` 对比扫描位置和可达边界 |
| 回溯为什么必须撤销选择 | 打开“组合”，输入 4、2。比较复制结果、递归返回和弹出 path 的先后 |
| 为什么动态规划要保留前两格 | 打开“打家劫舍”，跟着五步法推导 `0 2 7 11 11 12`。在算法对比中比较普通递归、记忆化、DP 和滚动变量 |
| 为什么单调栈使用下标 | 打开“每日温度”。在出栈后、写入答案前暂停，用今天和过去那天的下标相减 |
| 代码里真实的对象和指针是什么 | 点“逐行调试”。Java 使用 JDI，C++ 使用 GDB。按 F7 进入函数，F8 单步，Shift+F8 跳出，F9 继续 |
| 如何巩固和复习 | 先预测，再默写并运行样例。保存笔记与掌握等级，按 1、3、7、14、30 天的间隔复习。42 天计划支持编辑 |

内置动画按算法语义事件推进，源码高亮标注当前动作。C++ 课件运行本地原生程序并核对输出，动画中的中间状态由两种语言共用的教学模型给出。真实调试器停在可执行源码位置，可以观察赋值前后的实际内存和调用栈。历史回看不会倒转真实进程。详见 [架构说明](ARCHITECTURE.md)。

## 发布文件和源码

| 文件 | 用途 |
|---|---|
| [安装程序](https://github.com/AsyncEchoX/AlgoStudio-Desktop/releases/download/v1.0.1/AlgoStudio-Setup-1.0.1-x64.exe) | Windows x64 本地安装、更新和卸载 |
| [免安装版](https://github.com/AsyncEchoX/AlgoStudio-Desktop/releases/download/v1.0.1/AlgoStudio-Windows-x64.zip) | 完整解压后运行 AlgoStudio.exe |
| [独立练习包](https://github.com/AsyncEchoX/AlgoStudio-Desktop/releases/download/v1.0.1/AlgoStudio-Exercises.zip) | 每课独立的 Java、C++ 题解类、ACM 主程序、精简模板、中文说明和输入输出文件 |
| [SHA256SUMS.txt](https://github.com/AsyncEchoX/AlgoStudio-Desktop/releases/download/v1.0.1/SHA256SUMS.txt) | 上述三个发行文件的 SHA-256 校验值 |
| [对应版本源码](https://github.com/AsyncEchoX/AlgoStudio-Desktop/archive/refs/tags/v1.0.1.zip) | 八模块源码、原创课件、Gradle Wrapper、安装程序源码、测试和文档 |

独立练习可从各课的 `java\acm\Main.java` 或 `cpp\acm\main.cpp` 开始，标准输入见 `cases` 中的 `.in`，预期文本见同名 `.out`。关联练习的输入和原题接口可能不同，详见每课说明。应用不代交在线判题。

## 从源码构建

开发环境使用 Windows 11 x64、带 `javac`、`jlink` 和 `jpackage` 的 x64 JDK 21、PowerShell 及支持 zstd 的系统 `tar.exe`。安装程序由 Windows 自带的 .NET Framework x64 `csc.exe` 编译。完整回归需要可用的 Windows 桌面会话。建议预留数 GB 磁盘空间，使用路径较短的独立工作目录。

初次检出仓库，推荐直接运行 `build.cmd`，联网获取锁定的依赖。应用由 [八个 Gradle 模块](ARCHITECTURE.md) 组成。Java 课件和 C++ 课件在 [algo-library](algo-library)，界面在 [algo-desktop](algo-desktop)，安装与更新源码在 [tools/installer](tools/installer)。

~~~powershell
git clone https://github.com/AsyncEchoX/AlgoStudio-Desktop.git
Set-Location AlgoStudio-Desktop
.\build.cmd
~~~

### 可选方式　已备离线依赖

仅适用于已有本地 BuildKit 的开发环境。公开发布页不分发这个依赖缓存。将源码和 BuildKit 放在同一个父目录，使两个文件夹同级。

~~~text
D:\Algo\
  AlgoStudio\
    build-offline.cmd
    gradlew.bat
    tools\
  AlgoStudio-BuildKit\
    buildkit.sha256
    maven\
    packages\
~~~

双击 `build-offline.cmd`。脚本使用源码中的摘要清单核验 103 个依赖文件，复制到本工程的 `build`，以本地文件启动 Gradle，使用独立的 `GRADLE_USER_HOME`、本地仓库和 `--offline`。自选路径可以在源码根目录运行

~~~powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\tools\package.ps1 -BuildKit 'D:\Algo\AlgoStudio-BuildKit'
~~~

### 常规构建和复查

双击 `build.cmd`。代码会查找 JDK 21，Gradle Wrapper 获取固定版本发行包和 Maven 依赖。构建脚本下载并校验 OpenJFX JMOD 与 44 项 MSYS2 归档。在缓存完整的同一环境中，后续可调用 `.\build.cmd -Offline`。

~~~powershell
# 开发启动。若已有成品，根目录的 launch.cmd 会优先启动成品
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\tools\run.ps1

# 在当前工程完成常规在线构建后，用本机缓存重新生成并复检
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\tools\package.ps1 -Offline

# 对现有应用单独执行便携版自检，学习数据写入隔离目录
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\tools\verify.ps1
~~~

完整构建执行 JUnit、原生程序对照、画布和 DPI 检查，更新 `ALGORITHM_COVERAGE.md` 和构建统计，生成 `dist\AlgoStudio-Exercises.zip` 和自带运行时的应用。启动器自检通过后在 `dist` 输出 ZIP、安装程序和摘要文件。`-SkipTests` 用于开发期快速打包，仍运行 exe 自检。`-SkipZip` 同时跳过 ZIP 和安装程序。重新构建前请先关闭从当前 `dist` 启动的应用。

遇到启动、缩放、断点或编译异常，可先查 [常见问题与解决方法](KNOWN_ISSUES.md)。提交问题时建议附版本、示例输入、语言、主题、步号和复现过程。请遮盖截图中的个人信息，不要公开学习数据库、备份或账户凭据。

[Windows 构建工作流](.github/workflows/windows.yml) 在仓库中提供。无需安装系统级 Gradle、另一个 C++ 工具链或启动服务。检查命令、独立练习回归以及结果解释见 [测试报告](TEST_REPORT.md)。

### 发布文件的复核

[Windows x64 构建记录](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/workflows/windows.yml) 可查看每次测试和打包结果。GitHub 托管环境使用 Eclipse Temurin 21。不同 JDK 发行版、构建时间和打包环境可能产生不同的 SHA-256。下载时请使用同一发布页的校验清单。

若已备齐安装程序、免安装版、[练习包](https://github.com/AsyncEchoX/AlgoStudio-Desktop/releases/download/v1.0.1/AlgoStudio-Exercises.zip) 和校验清单，在源码根目录下用 Python 3.11 或更高版本运行下面的命令。把 `dist` 换成这四个文件所在的目录。

~~~powershell
python -X utf8 -B tools/installer/audit-release.py dist --version 1.0.1
~~~

脚本只读取文件，核对三个下载包的摘要、练习源码数量、归档内的敏感文件与常见凭据特征，并比较安装器内嵌的 ZIP 和安装、卸载清单。它不能替代发布者签名。

<details>
<summary>维护者如何将通过验证的构建加入发布草稿</summary>

1. 先在本地检查待提交文件，排除用户数据、凭据、构建缓存和本机配置。主分支的 Windows 测试和包内检查全部通过后，记下 `AlgoStudio-Windows-x64` 的制品编号和 SHA-256。
2. 在 GitHub 建立一份以 `AlgoStudio 1.0.1 ` 开头、目标为 `main` 的发布草稿。仓库所有者在 Actions 中打开 Windows x64，选择 Run workflow 和 `main`。输入 `制品编号:64位十六进制摘要`。留空只会构建和测试。
3. 手动步骤核对仓库、分支、提交、构建结果和制品摘要，再次扫描四份文件，只给匹配的草稿添加附件。遇到同名异内容附件时会停止。通常的推送和拉取请求没有此步骤的写入权限。
4. 查看运行日志与草稿中四个附件的大小和摘要，确认版本和目标提交后手动发布。公开下载后再用同一清单复核。

</details>

## 维护和参考范围

- [架构](ARCHITECTURE.md) · [课程开发和源码行映射](LESSON_FORMAT.md) · [路线图](ROADMAP.md) · [进度](PROGRESS.md)
- [已知问题与排查](KNOWN_ISSUES.md) · [第三方组件与许可](THIRD_PARTY.md) · [逐课覆盖](ALGORITHM_COVERAGE.md)
- 交互研究参考 [图码](https://totuma.cn/)、[图码 GUI](https://totuma.cn/gui)、[在线 IDE](https://ide.totuma.cn/) 的公开页面。实测了链表创建与插入、回退、继续和断点。二分查找的部分自定义交互要求登录，未进入受限页面。课程、代码、渲染和桌面布局独立编写。没有对受限功能或逐帧一致性作出保证。
- 题单依据 [力扣热题 100](https://leetcode.cn/studyplan/top-100-liked/) 的核对快照。可在画布工具栏点击题号或右键复制地址。标有“练习”的链接表示相关变式。详情见 [数据文件](algo-library/src/main/resources/hot100.tsv)。
