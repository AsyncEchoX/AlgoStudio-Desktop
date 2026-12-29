struct TreeNode { // @32 每个节点保存值与两条孩子指针
    int val; // @33
    TreeNode *left = nullptr, *right = nullptr; // @34 新节点的两侧均为空
    explicit TreeNode(int x) : val(x) {} // @35 初始化节点值
};

class Solution {
    deque<TreeNode> nodes; // 容器拥有各节点，尾部追加时已有节点地址保持有效
public:
    unordered_map<int,int> pos; // @5 保存各键在中序数组中的下标
    int cursor = 0; // @6

    TreeNode* buildTree(const vector<int>& preorder, const vector<int>& inorder) { // @8 按前序取根，按中序分区
        if (preorder.size() != inorder.size()) throw invalid_argument("两行长度必须相等"); // @9
        pos.clear(); // @10
        cursor = 0; // @11
        for (int i = 0; i < int(inorder.size()); ++i) { // @12
            if (!pos.emplace(inorder[i], i).second) throw invalid_argument("请使用互不重复的节点值"); // @13 emplace 的第二个返回量说明是否首次插入
        }
        TreeNode* root = build(preorder, 0, int(inorder.size())); // @15
        return root; // @16
    }

    TreeNode* build(const vector<int>& preorder, int left, int right) { // @19 为当前中序区间创建子树
        if (left >= right) { // @20
            return nullptr; // @21 空区间不消耗前序元素
        }
        int val = preorder.at(cursor++); // @23
        int mid = pos.contains(val) ? pos.at(val) : -1; // @24 查询失败时保留非法位置
        if (mid < left || mid >= right) throw invalid_argument("前序和中序不对应同一棵互异值二叉树"); // @25
        TreeNode* p = &nodes.emplace_back(val); // @26 在稳定地址上构造本层的根
        p->left = build(preorder, left, mid); // @27
        p->right = build(preorder, mid + 1, right); // @28
        return p; // @29
    }

    vector<string> encode(TreeNode* root) { // @39 按层保存数值和中间缺失的孩子
        vector<string> values; // @40 使用字符串同时表示节点值和 null 标记
        vector<TreeNode*> q; // @41 输出时允许空指针占位
        q.push_back(root); // @42
        for (size_t i = 0; i < q.size(); ++i) { // @43
            TreeNode* p = q[i]; // @44
            values.push_back(p ? to_string(p->val) : "null"); // @45 缺失的孩子写作 null
            if (p) { q.push_back(p->left); q.push_back(p->right); } // @46
        }
        while (!values.empty() && values.back() == "null") values.pop_back(); // @48 去掉尾部空位
        return values; // @49
    }
};
%%
auto pre = in.ints();
auto order = in.ints();
in.check(pre.size() <= 31, "最多 31 个节点");
return s.encode(s.buildTree(pre, order));
