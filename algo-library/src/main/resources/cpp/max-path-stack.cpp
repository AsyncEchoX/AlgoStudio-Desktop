struct TreeNode { // 每个节点保存值与两条孩子指针
    int val; // 节点的值
    TreeNode *left = nullptr, *right = nullptr; // 新节点的两侧均为空
    explicit TreeNode(int x) : val(x) {} // 初始化节点值
};

class Solution {
    deque<TreeNode> nodes; // 容器拥有各节点，尾部追加时已有节点地址保持有效
public:
    int maxPathSum(TreeNode* root) { // @5
        return int(maximum(root)); // @6
    }
    long long maximum(TreeNode* root) { // @8
        vector<TreeNode*> order; // @9
        vector<TreeNode*> st; // @10
        st.push_back(root); // @11
        while (!st.empty()) { // @12
            TreeNode* p = st.back(); st.pop_back(); // @13
            order.push_back(p); // @14
            if (p->left) st.push_back(p->left); // @15
            if (p->right) st.push_back(p->right); // @16
        }
        unordered_map<TreeNode*,long long> gain; // @18
        long long best = LLONG_MIN; // @19
        for (int i = int(order.size()) - 1; i >= 0; i--) { // @20
            TreeNode* p = order[i]; // @21
            long long a = p->left ? max(0LL,gain.at(p->left)) : 0; // @22
            long long b = p->right ? max(0LL,gain.at(p->right)) : 0; // @23
            best = max(best, a + b + p->val); // @24
            long long arm = p->val + max(a, b); // @25
            gain[p] = arm; // @26
        }
        return best; // @28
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
};
%%
auto a = in.words();
in.check(a.size() <= 63, "树的层序输入最多 63 个位置");
auto root = s.tree(a);
in.check(root != nullptr, "最大路径和需要至少一个节点");
return s.maximum(root);
