struct TreeNode { // @19 每个节点保存值与两条孩子指针
    int val; // @20
    TreeNode *left = nullptr, *right = nullptr; // @21 新节点的两侧均为空
    explicit TreeNode(int x) : val(x) {} // @22 初始化节点值
};

class Solution {
    deque<TreeNode> nodes; // 容器拥有各节点，尾部追加时已有节点地址保持有效
public:
    TreeNode* invertTree(TreeNode* root) { // @5 原地交换每个节点的两棵子树
        deque<TreeNode*> q; // @6 保存等待翻转的节点地址
        if (root) q.push_back(root); // @7
        while (!q.empty()) { // @8
            TreeNode* p = q.front(); // 先读取队首地址
            q.pop_front(); // @9 将本次要处理的节点移出队列
            TreeNode* tmp = p->left; // @10
            p->left = p->right; // @11
            p->right = tmp; // @12
            if (p->left) q.push_back(p->left); // @13
            if (p->right) q.push_back(p->right); // @14
        }
        return root; // @16
    }

    int decode(const string& s) { // 要求完整的十进制整数，拒绝数字后的非法字符
        size_t used = 0; // 记录实际解析的字符数
        int value = stoi(s, &used); // 超出 int 范围会抛出异常
        if (used != s.size()) throw invalid_argument("节点必须是整数或 null"); // 不能只解析一部分
        return value; // 返回节点值
    }

    TreeNode* tree(const vector<string>& a) { // @25 从紧凑层序还原孩子关系
        if (a.empty() || (a.size() == 1 && a[0] == "null")) return nullptr; // @26 空树
        if (a[0] == "null") throw invalid_argument("空根不能再有孩子"); // @27
        TreeNode* root = &nodes.emplace_back(decode(a[0])); // @28 先分配树根
        deque<TreeNode*> q; // @29 仅保存等待连接孩子的真实节点
        q.push_back(root); // @30
        size_t i = 1; // @31
        while (i < a.size()) { // @32
            if (q.empty()) throw invalid_argument("输入中有找不到父节点的孩子"); // @33
            TreeNode* p = q.front(); // 取出第一个等待连接的父节点
            q.pop_front(); // @34 出队后在下一个父节点之前消费两个位置
            if (a[i] != "null") q.push_back(p->left = &nodes.emplace_back(decode(a[i]))); // @35 连接左孩子并入队
            ++i; // @36
            if (i < a.size() && a[i] != "null") q.push_back(p->right = &nodes.emplace_back(decode(a[i]))); // @37 连接右孩子并入队
            ++i; // @38
        }
        return root; // @40
    }

    vector<string> encode(TreeNode* root) { // @43 按层保存数值和中间缺失的孩子
        vector<string> values; // @44 使用字符串同时表示节点值和 null 标记
        vector<TreeNode*> q; // @45 输出时允许空指针占位
        q.push_back(root); // @46
        for (size_t i = 0; i < q.size(); ++i) { // @47
            TreeNode* p = q[i]; // @48
            values.push_back(p ? to_string(p->val) : "null"); // @49 缺失的孩子写作 null
            if (p) { q.push_back(p->left); q.push_back(p->right); } // @50
        }
        while (!values.empty() && values.back() == "null") values.pop_back(); // @52 去掉尾部空位
        return values; // @53
    }
};
%%
auto a = in.words();
in.check(a.size() <= 63, "树的层序输入最多 63 个位置");
return s.encode(s.invertTree(s.tree(a)));
