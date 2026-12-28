# 第三方组件与来源

以下版本对应本次 Windows x64 便携目录。源码工程中的 Gradle Wrapper、构建依赖与测试依赖另列。许可原文随相应组件或 `licenses` 目录提供，具体适用条款以各项目和实际分发文件为准。

## 应用运行环境

| 组件 | 用途和来源 | 随附材料 |
|---|---|---|
| [Microsoft Build of OpenJDK 21.0.13.0.2](https://www.microsoft.com/openjdk)（本机）或 [Eclipse Temurin 21](https://adoptium.net/temurin/releases/?version=21)（GitHub 托管 Windows） | 通过 jlink 构建专用 Java 运行时，包含编译器、JDI 和子 JVM。具体版本可查阅 `runtime/release` 或运行 `runtime\bin\java.exe -version` | `runtime/release`、`runtime/legal` 中各模块的 LICENSE、附加条款与第三方声明 |
| [OpenJFX 21.0.8](https://openjfx.io/) | 窗口、控件和画布。构建脚本校验 [Windows x64 JMOD](https://download2.gluonhq.com/openjfx/21.0.8/openjfx-21.0.8_windows-x64_bin-jmods.zip) | `runtime/legal/javafx.base`、`javafx.graphics` 和 `javafx.controls` |
| [JetBrains Mono](https://github.com/JetBrains/JetBrainsMono) | 离线代码字体，SIL Open Font License 1.1 | `JetBrainsMono-OFL.txt`。工程中见 `algo-desktop/src/main/resources/fonts/OFL.txt` |
| [RichTextFX 0.11.5](https://github.com/FXMisc/RichTextFX) | 源码编辑和段落样式 | [BSD 许可](licenses/RichTextFX.txt) |
| [Flowless 0.7.4](https://github.com/FXMisc/Flowless)、[ReactFX 2.0-M5](https://github.com/TomasMikula/ReactFX)、[UndoFX 2.1.1](https://github.com/FXMisc/UndoFX)、[WellBehavedFX 0.3.3](https://github.com/FXMisc/WellBehavedFX) | 虚拟滚动、事件、撤销与按键处理 | [Flowless](licenses/Flowless.txt)、[ReactFX](licenses/ReactFX.txt)、[UndoFX](licenses/UndoFX.txt)、[WellBehavedFX](licenses/WellBehavedFX.txt) |
| [Xerial SQLite JDBC 3.49.1.0](https://github.com/xerial/sqlite-jdbc) | 本地 SQLite 驱动，原始 JAR 中包含多个平台的本地库 | [Apache 2.0](licenses/sqlite-jdbc-LICENSE.txt)、[Zentus 声明](licenses/sqlite-jdbc-LICENSE.zentus.txt) |
| [Gson 2.12.1](https://github.com/google/gson)、[Error Prone Annotations 2.36.0](https://github.com/google/error-prone) | JSON、依赖注解 | [Apache 2.0](licenses/gson.txt) |
| [SLF4J API 与 NOP 1.7.36](https://www.slf4j.org/) | JDBC 日志接口及空实现 | [MIT 许可](licenses/slf4j.txt) |

## GNU C++ 工具链与 CPython

应用使用 [MSYS2 UCRT64 二进制仓库](https://repo.msys2.org/mingw/ucrt64/) 中的 [GCC](https://packages.msys2.org/packages/mingw-w64-ucrt-x86_64-gcc) 16.2.0、[GDB](https://packages.msys2.org/packages/mingw-w64-ucrt-x86_64-gdb) 18.1、Binutils、MinGW-w64、Python 3.14、标准库、头文件及其依赖。编译与调试通过独立进程完成。程序未修改这些工具的源代码。随包的课程执行文件由本工程的 C++ 课件另行生成。

- Python 课件、默写和代码实验室共用随包的 [CPython 3.14.11](https://www.python.org/) 与标准库。解释器位于 `cpp/bin/python.exe`，许可文本位于 `cpp/share/licenses/python3.14/LICENSE`。分发包排除了上游测试目录。Python 课程实现及脚本跟踪器由本项目编写。
- [源码包与二进制对照表](licenses/MSYS2-sources.tsv) 逐行列出 44 项锁定依赖，包含 37 份不同的同版本源码包链接。上游发布位置为 [MSYS2 源码仓库](https://repo.msys2.org/mingw/sources/)。[GCC 源码包](https://repo.msys2.org/mingw/sources/mingw-w64-gcc-16.2.0-9.src.tar.zst) 与 [GDB 源码包](https://repo.msys2.org/mingw/sources/mingw-w64-gdb-18.1-4.src.tar.zst) 可分别获取。
- `cpp/cpp-toolchain.tsv` 为打包时的锁定清单，源码工程原件在 `tools/cpp-toolchain.tsv`。每行包含二进制包名、SHA-256、包基名、版本、上游许可标识、项目主页。可用 [MSYS2 软件包管理说明](https://www.msys2.org/docs/package-management/) 核对来源。
- 原始发行包的许可证保留在 `cpp/share/licenses`。GNU GPL 第三版正文与 GCC Runtime Library Exception 位于 `cpp/share/licenses/gcc/COPYING3` 和 `COPYING.RUNTIME`。GDB 使用 GPL 第三版或后续版本，GCC 运行库例外仅适用于上游明确标注适用的文件。工具链各子包可能使用不同许可。

## 构建与教学资料

开发使用 [Gradle 9.8.2](https://gradle.org/) 和 [JUnit Jupiter 5.12.2](https://junit.org/junit5/)，两者不参与便携版课程运行。Gradle Wrapper 的发行包哈希记录在 `gradle/wrapper/gradle-wrapper.properties`。Windows 工作流使用 GitHub Actions。演示视频录自本工程的 JavaFX 场景，编码器仅用于制作演示，应用无需视频组件。

内容组织参考[图码](https://totuma.cn/)、[图码 GUI](https://totuma.cn/gui) 和[在线 IDE](https://ide.totuma.cn/) 的公开交互。题号、题名、分类和链接依据[力扣热题 100](https://leetcode.cn/studyplan/top-100-liked/)及关联题目页面核对。课程说明、示例、代码、动画布局与界面由本工程独立编写。应用无须登录上述服务，不内嵌其网站或下载其运行脚本。

[代码随想录算法路线](https://programmercarl.com/algo/)与 [Hot100 讲解](https://programmercarl.com/hot100/)由代码随想录提供。随包的[文章索引](https://github.com/AsyncEchoX/AlgoStudio-Desktop/blob/v1.2.0/algo-library/src/main/resources/tutorials.tsv)只保存课程对应关系、类型、短标题及页面路径，核对日期为 2026-12-28。文章、插图、视频与示例代码均留在原站，版权归相应作者。选择链接后由系统浏览器访问原站。

[CodeTop](https://codetop.cc/) 题单采用 2026-12-28 默认总榜的前 100 项，其他课程按同日总榜的 1,160 条记录核对。只保留课例涉及的匹配信息、关联状态和频度，中文练习题面、限制和首例解释由项目独立撰写。排名、难度、题号和出现次数按该次快照记录，出现次数对应榜单中的“频度”。课例、算法分组、最优解推荐和选择理由由本项目编写。运行时无需连接 CodeTop，也不读取个人面试或刷题记录。源码中的 [题目索引](https://github.com/AsyncEchoX/AlgoStudio-Desktop/blob/v1.2.0/algo-library/src/main/resources/codetop100.tsv) 和 [解法索引](https://github.com/AsyncEchoX/AlgoStudio-Desktop/blob/v1.2.0/algo-library/src/main/resources/solutions.tsv) 可供核对。
