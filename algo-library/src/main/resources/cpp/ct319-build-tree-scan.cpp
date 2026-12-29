struct TreeNode { // 每个节点保存值与两条孩子指针
    int val; // 节点的值
    TreeNode *left = nullptr, *right = nullptr; // 新节点的两侧均为空
    explicit TreeNode(int x) : val(x) {} // 初始化节点值
};

class Solution {
    deque<TreeNode> nodes; // 容器拥有各节点，尾部追加时已有节点地址保持有效
public:
    TreeNode* buildTree(vector<int>& pre, vector<int>& order) { // @5
        int n = int(pre.size()); // @6
        TreeNode* root = build(pre, order, 0, 0, n); // @7
        return root; // @8
    }
    TreeNode* build(vector<int>& pre, vector<int>& order, int begin, int lo, int hi) { // @10
        if (lo == hi) { // @11
            return nullptr; // @12
        }
        int mid = lo; // @14
        while (mid < hi && order[mid] != pre[begin]) { // @15
            mid++; // @16
        }
        if (mid == hi) { // @18
            throw invalid_argument("两行遍历不一致"); // @19
        }
        TreeNode* root = &nodes.emplace_back(pre[begin]); // @21
        TreeNode* a = build(pre, order, begin + 1, lo, mid); // @22
        root->left = a; // @23
        TreeNode* b = build(pre, order, begin + 1 + mid - lo, mid + 1, hi); // @24
        root->right = b; // @25
        return root; // @26
    }

    vector<string> encode(TreeNode* root) { // 按层保存数值和中间缺失的孩子
        vector<string> values; // 使用字符串同时表示节点值和 null 标记
        vector<TreeNode*> q; // 输出时允许空指针占位
        q.push_back(root); // 从树根开始
        for (size_t i = 0; i < q.size(); ++i) { // 模拟队列的读取位置
            TreeNode* p = q[i]; // 取得当前层序项
            values.push_back(p ? to_string(p->val) : "null"); // 缺失的孩子写作 null
            if (p) { q.push_back(p->left); q.push_back(p->right); } // 空位置不再展开
        }
        while (!values.empty() && values.back() == "null") values.pop_back(); // 去掉尾部空位
        return values; // 空树输出 []
    }
};
%%
auto pre = in.ints();
auto order = in.ints();
in.check(pre.size()<=31 && pre.size()==order.size() && set<int>(order.begin(),order.end()).size()==order.size(), "遍历必须等长、节点互异且不超过 31 个");
return s.encode(s.buildTree(pre, order));
