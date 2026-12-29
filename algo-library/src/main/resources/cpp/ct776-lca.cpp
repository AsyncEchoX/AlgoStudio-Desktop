struct TreeNode { // @20 每个节点保存值与两条孩子指针
    int val; // @21
    TreeNode *left = nullptr, *right = nullptr; // @22 新节点的两侧均为空
    explicit TreeNode(int x) : val(x) {} // @23 初始化节点值
};

class Solution {
    deque<TreeNode> nodes; // 容器拥有各节点，尾部追加时已有节点地址保持有效
public:
    TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) { // @5 查找两目标的最近公共祖先
        TreeNode* answer = find(root, p, q); // @6
        return answer; // @7
    }

    TreeNode* find(TreeNode* v, TreeNode* p, TreeNode* q) { // @10 返回本子树中找到的目标或最近公共祖先
        if (!v || v == p || v == q) { // @11 匹配具体的节点地址
            return v; // @12
        }
        TreeNode* a = find(v->left, p, q); // @14
        TreeNode* b = find(v->right, p, q); // @15
        TreeNode* result = !a ? b : !b ? a : v; // @16
        return result; // @17
    }

    int decode(const string& s) { // 要求完整的十进制整数，拒绝数字后的非法字符
        size_t used = 0; // 记录实际解析的字符数
        int value = stoi(s, &used); // 超出 int 范围会抛出异常
        if (used != s.size()) throw invalid_argument("节点必须是整数或 null"); // 不能只解析一部分
        return value; // 返回节点值
    }

    TreeNode* tree(const vector<string>& a) { // @26 从紧凑层序还原孩子关系
        if (a.empty() || (a.size() == 1 && a[0] == "null")) return nullptr; // @27 空树
        if (a[0] == "null") throw invalid_argument("空根不能再有孩子"); // @28
        TreeNode* root = &nodes.emplace_back(decode(a[0])); // @29 先分配树根
        deque<TreeNode*> q; // @30 仅保存等待连接孩子的真实节点
        q.push_back(root); // @31
        size_t i = 1; // @32
        while (i < a.size()) { // @33
            if (q.empty()) throw invalid_argument("输入中有找不到父节点的孩子"); // @34
            TreeNode* p = q.front(); // 取出第一个等待连接的父节点
            q.pop_front(); // @35 出队后在下一个父节点之前消费两个位置
            if (a[i] != "null") q.push_back(p->left = &nodes.emplace_back(decode(a[i]))); // @36 连接左孩子并入队
            ++i; // @37
            if (i < a.size() && a[i] != "null") q.push_back(p->right = &nodes.emplace_back(decode(a[i]))); // @38 连接右孩子并入队
            ++i; // @39
        }
        return root; // @41
    }

    array<TreeNode*,2> targets(TreeNode* root, int x, int y) { // @44 按两项互异的值定位目标地址
        if (x == y) throw invalid_argument("请选择两个不同的目标值"); // @45
        deque<TreeNode*> q; // @46
        if (root) q.push_back(root); // @47
        unordered_set<int> seen; // @48
        array<TreeNode*,2> pair{}; // @49 初始两个地址都为空
        while (!q.empty()) { // @50
            TreeNode* p = q.front(); // 先取出队首的父节点地址
            q.pop_front(); // @51 弹出刚读出的节点
            if (!seen.insert(p->val).second) throw invalid_argument("目标按值指定，请输入互异的节点值"); // @52
            if (p->val == x) pair[0] = p; // @53
            if (p->val == y) pair[1] = p; // @54
            if (p->left) q.push_back(p->left); // @55
            if (p->right) q.push_back(p->right); // @56
        }
        if (!pair[0] || !pair[1]) throw invalid_argument("两个目标必须都在树内"); // @58
        return pair; // @59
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
