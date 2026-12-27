struct TreeNode { // @21 每个节点保存值与两条孩子指针
    int val; // @22
    TreeNode *left = nullptr, *right = nullptr; // @23 新节点的两侧均为空
    explicit TreeNode(int x) : val(x) {} // @24 初始化节点值
};

class Solution {
    deque<TreeNode> nodes; // 容器拥有各节点，尾部追加时已有节点地址保持有效
public:
    TreeNode* sortedArrayToBST(const vector<int>& nums) { // @5 从严格递增数组生成高度平衡的搜索树
        TreeNode* root = build(nums, 0, int(nums.size())); // @6
        return root; // @7
    }

    TreeNode* build(const vector<int>& a, int left, int right) { // @10 在左闭右开区间中选根
        if (left >= right) { // @11
            return nullptr; // @12 空区间对应空孩子
        }
        int mid = left + (right - left) / 2; // @14
        TreeNode* p = &nodes.emplace_back(a[mid]); // @15 在容器尾部构造根并取得地址
        p->left = build(a, left, mid); // @16
        p->right = build(a, mid + 1, right); // @17
        return p; // @18
    }

    vector<string> encode(TreeNode* root) { // @28 按层保存数值和中间缺失的孩子
        vector<string> values; // @29 使用字符串同时表示节点值和 null 标记
        vector<TreeNode*> q; // @30 输出时允许空指针占位
        q.push_back(root); // @31
        for (size_t i = 0; i < q.size(); ++i) { // @32
            TreeNode* p = q[i]; // @33
            values.push_back(p ? to_string(p->val) : "null"); // @34 缺失的孩子写作 null
            if (p) { q.push_back(p->left); q.push_back(p->right); } // @35
        }
        while (!values.empty() && values.back() == "null") values.pop_back(); // @37 去掉尾部空位
        return values; // @38
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 31, "最多 31 个键");
for (size_t i = 1; i < a.size(); ++i)
    in.check(a[i-1] < a[i], "需要严格递增数组");
return s.encode(s.sortedArrayToBST(a));
