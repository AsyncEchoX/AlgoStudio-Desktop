struct TreeNode { // @24 每个节点保存值与两条孩子指针
    int val; // @25
    TreeNode *left = nullptr, *right = nullptr; // @26 新节点的两侧均为空
    explicit TreeNode(int x) : val(x) {} // @27 初始化节点值
};

class Solution {
    deque<TreeNode> nodes; // 容器拥有各节点，尾部追加时已有节点地址保持有效
public:
    int best = 0; // @5 记录目前最长的路径边数

    int diameterOfBinaryTree(TreeNode* root) { // @7 每个节点都可能是最长路径的最高点
        best = 0; // @8
        height(root); // @9
        return best; // @10
    }

    int height(TreeNode* p) { // @13 计算高度时顺便检查经过当前节点的直径候选
        if (!p) { // @14
            return 0; // @15
        }
        int left = height(p->left); // @17
        int right = height(p->right); // @18
        best = max(best, left + right); // @19
        int h = max(left, right) + 1; // @20
        return h; // @21
    }

    int decode(const string& s) { // 要求完整的十进制整数，拒绝数字后的非法字符
        size_t used = 0; // 记录实际解析的字符数
        int value = stoi(s, &used); // 超出 int 范围会抛出异常
        if (used != s.size()) throw invalid_argument("节点必须是整数或 null"); // 不能只解析一部分
        return value; // 返回节点值
    }

    TreeNode* tree(const vector<string>& a) { // @30 从紧凑层序还原孩子关系
        if (a.empty() || (a.size() == 1 && a[0] == "null")) return nullptr; // @31 空树
        if (a[0] == "null") throw invalid_argument("空根不能再有孩子"); // @32
        TreeNode* root = &nodes.emplace_back(decode(a[0])); // @33 先分配树根
        deque<TreeNode*> q; // @34 仅保存等待连接孩子的真实节点
        q.push_back(root); // @35
        size_t i = 1; // @36
        while (i < a.size()) { // @37
            if (q.empty()) throw invalid_argument("输入中有找不到父节点的孩子"); // @38
            TreeNode* p = q.front(); // 取出第一个等待连接的父节点
            q.pop_front(); // @39 出队后在下一个父节点之前消费两个位置
            if (a[i] != "null") q.push_back(p->left = &nodes.emplace_back(decode(a[i]))); // @40 连接左孩子并入队
            ++i; // @41
            if (i < a.size() && a[i] != "null") q.push_back(p->right = &nodes.emplace_back(decode(a[i]))); // @42 连接右孩子并入队
            ++i; // @43
        }
        return root; // @45
    }
};
%%
auto a = in.words();
in.check(a.size() <= 63, "树的层序输入最多 63 个位置");
return s.diameterOfBinaryTree(s.tree(a));
