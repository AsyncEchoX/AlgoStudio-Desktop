struct TreeNode { // 每个节点保存值与两条孩子指针
    int val; // 节点的值
    TreeNode *left = nullptr, *right = nullptr; // 新节点的两侧均为空
    explicit TreeNode(int x) : val(x) {} // 初始化节点值
};

class Solution {
    deque<TreeNode> nodes; // 容器拥有各节点，尾部追加时已有节点地址保持有效
public:
    TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) { // @5
        unordered_map<TreeNode*,TreeNode*> parent; // @6
        deque<TreeNode*> todo; // @7
        todo.push_back(root); // @8
        while (!todo.empty()) { // @9
            TreeNode* cur = todo.front(); todo.pop_front(); // @10
            if (cur->left != nullptr) { // @11
                parent[cur->left] = cur; // @12
                todo.push_back(cur->left); // @13
            }
            if (cur->right != nullptr) { // @15
                parent[cur->right] = cur; // @16
                todo.push_back(cur->right); // @17
            }
        }
        unordered_set<TreeNode*> seen; // @20
        while (p != nullptr) { // @21
            seen.insert(p); // @22
            p = parent.count(p) ? parent.at(p) : nullptr; // @23
        }
        while (!seen.count(q)) { // @25
            q = parent.at(q); // @26
        }
        return q; // @28
    }

    int decode(const string& s) { // 要求完整的十进制整数，拒绝数字后的非法字符
        size_t used = 0; // 记录实际解析的字符数
        int value = stoi(s, &used); // 超出 int 范围会抛出异常
        if (used != s.size()) throw invalid_argument("节点必须是整数或 null"); // 不能只解析一部分
        return value; // 返回节点值
    }

    TreeNode* tree(const vector<string>& a) { // 从紧凑层序还原孩子关系
        if (a.empty() || (a.size() == 1 && a[0] == "null")) return nullptr; // 空树
        if (a[0] == "null") throw invalid_argument("空根不能再有孩子"); // 该输入不符合紧凑层序约束
        TreeNode* root = &nodes.emplace_back(decode(a[0])); // 先分配树根
        deque<TreeNode*> q; // 仅保存等待连接孩子的真实节点
        q.push_back(root); // 从根开始顺序建树
        size_t i = 1; // 从根之后的首个孩子开始
        while (i < a.size()) { // 每轮给一个父节点连接孩子
            if (q.empty()) throw invalid_argument("输入中有找不到父节点的孩子"); // 该输入不符合紧凑层序约束
            TreeNode* p = q.front(); // 取出第一个等待连接的父节点
            q.pop_front(); // 出队后在下一个父节点之前消费两个位置
            if (a[i] != "null") q.push_back(p->left = &nodes.emplace_back(decode(a[i]))); // 连接左孩子并入队
            ++i; // 消费当前孩子位置
            if (i < a.size() && a[i] != "null") q.push_back(p->right = &nodes.emplace_back(decode(a[i]))); // 连接右孩子并入队
            ++i; // 消费当前孩子位置
        }
        return root; // 返回组装好的根
    }

    array<TreeNode*,2> targets(TreeNode* root, int x, int y) { // 按两项互异的值定位目标地址
        if (x == y) throw invalid_argument("请选择两个不同的目标值"); // 两个目标需对应不同的节点
        deque<TreeNode*> q; // 遍历树中的所有对象
        if (root) q.push_back(root); // 空树没有可选目标
        unordered_set<int> seen; // 按值输入时必须唯一
        array<TreeNode*,2> pair{}; // 初始两个地址都为空
        while (!q.empty()) { // 枚举实际节点
            TreeNode* p = q.front(); // 先取出队首的父节点地址
            q.pop_front(); // 弹出刚读出的节点
            if (!seen.insert(p->val).second) throw invalid_argument("目标按值指定，请输入互异的节点值"); // 拒绝同值的不同对象，以免无法确定目标身份
            if (p->val == x) pair[0] = p; // 第一项目标
            if (p->val == y) pair[1] = p; // 第二项目标
            if (p->left) q.push_back(p->left); // 加入左侧
            if (p->right) q.push_back(p->right); // 加入右侧
        }
        if (!pair[0] || !pair[1]) throw invalid_argument("两个目标必须都在树内"); // 只找到一个目标时不能误报为公共祖先
        return pair; // 保留原对象身份
    }
};
%%
auto a = in.words();
in.check(a.size() <= 63, "树的层序输入最多 63 个位置");
auto root = s.tree(a);
int x = in.num();
int y = in.num();
auto pair = s.targets(root, x, y);
return s.lowestCommonAncestor(root, pair[0], pair[1])->val;
