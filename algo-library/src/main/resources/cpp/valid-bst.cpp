struct TreeNode { // @22 每个节点保存值与两条孩子指针
    int val; // @23
    TreeNode *left = nullptr, *right = nullptr; // @24 新节点的两侧均为空
    explicit TreeNode(int x) : val(x) {} // @25 初始化节点值
};

class Solution {
    deque<TreeNode> nodes; // 容器拥有各节点，尾部追加时已有节点地址保持有效
public:
    bool isValidBST(TreeNode* root) { // @5 验证所有节点是否都落在祖先允许的范围内
        bool ok = valid(root, LLONG_MIN, LLONG_MAX); // @6 用 64 位开区间容纳整个 int 值域
        return ok; // @7
    }

    bool valid(TreeNode* p, long long low, long long high) { // @10 同时携带下界和上界
        if (!p) { // @11
            return true; // @12
        }
        if (p->val <= low || p->val >= high) { // @14
            return false; // @15
        }
        bool left = valid(p->left, low, p->val); // @17
        bool ok = left && valid(p->right, p->val, high); // @18
        return ok; // @19
    }

    int decode(const string& s) { // 要求完整的十进制整数，拒绝数字后的非法字符
        size_t used = 0; // 记录实际解析的字符数
        int value = stoi(s, &used); // 超出 int 范围会抛出异常
        if (used != s.size()) throw invalid_argument("节点必须是整数或 null"); // 不能只解析一部分
        return value; // 返回节点值
    }

    TreeNode* tree(const vector<string>& a) { // @28 从紧凑层序还原孩子关系
        if (a.empty() || (a.size() == 1 && a[0] == "null")) return nullptr; // @29 空树
        if (a[0] == "null") throw invalid_argument("空根不能再有孩子"); // @30
        TreeNode* root = &nodes.emplace_back(decode(a[0])); // @31 先分配树根
        deque<TreeNode*> q; // @32 仅保存等待连接孩子的真实节点
        q.push_back(root); // @33
        size_t i = 1; // @34
        while (i < a.size()) { // @35
            if (q.empty()) throw invalid_argument("输入中有找不到父节点的孩子"); // @36
            TreeNode* p = q.front(); // 取出第一个等待连接的父节点
            q.pop_front(); // @37 出队后在下一个父节点之前消费两个位置
            if (a[i] != "null") q.push_back(p->left = &nodes.emplace_back(decode(a[i]))); // @38 连接左孩子并入队
            ++i; // @39
            if (i < a.size() && a[i] != "null") q.push_back(p->right = &nodes.emplace_back(decode(a[i]))); // @40 连接右孩子并入队
            ++i; // @41
        }
        return root; // @43
    }
};
%%
auto a = in.words();
in.check(a.size() <= 63, "树的层序输入最多 63 个位置");
return s.isValidBST(s.tree(a));
