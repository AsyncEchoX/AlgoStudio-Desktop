# 力扣题库快照

[2026-12-30 目录](../../algo-library/src/main/resources/leetcode/catalog-20261230.tsv)只保存公开元数据。两个题号分别是平台内部 questionId 和页面展示编号，slug 指向 [力扣中国站](https://leetcode.cn/problemset/)。用编号与 slug 核对课件，不能从同名题、同一算法或相关推荐推断已经完成。如果题目有多条 CodeTop 记录，题库只显示一个入口，排名列表保持原样。

| 官方分类 | 题目 | 简单 | 中等 | 困难 | 标记为会员 |
|---|---:|---:|---:|---:|---:|
| 算法 | 4,018 | 904 | 2,122 | 992 | 546 |
| 数据库 | 323 | 113 | 144 | 66 | 218 |

另有 109 道面试题、67 道 JavaScript、15 道 pandas、9 道并发和 4 道 Shell。各分类互斥。总计 4,545 条，包括连续的 1–4,157 以及 388 个带前缀的编号。会员标记反映快照日期的公开状态。仅有目录的题目可以前往力扣查看，对应网页可能要求登录或会员。第 4152 题当日没有中文标题，保留英文名。

## 复核和更新

从仓库根目录使用 Python 3.11 以上的标准库。下列命令离线检查编号、分类、顺序、列数和重复项。

~~~bash
python3 -B tools/leetcode/catalog.py
~~~

更新时另取目录并指定新文件名。使用公开分类接口的 all、algorithms、database 三份清单与公开 GraphQL 的 allQuestions 进行交叉核对。只请求编号、网址名、中文标题、分类、难度、会员标记和主题，不使用 Cookie 或学习记录，不收集题面、提交或题解。原始 JSON 存在临时目录，不提交到 Git。

~~~bash
python3 -B tools/leetcode/catalog.py --fetch --source ../catalog-source --new ../candidate.tsv
~~~

比较新旧文件中的内部编号、展示号和网页路径，再更新客户端快照日期。原课例 ID 保持不变。力扣题号、CodeTop 名次和课例 ID 分开维护。CodeTop 的历史次数留在原始快照内，榜单以外的题不设置虚构的排名或次数。
