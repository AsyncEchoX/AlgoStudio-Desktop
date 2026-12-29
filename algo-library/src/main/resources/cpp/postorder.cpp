class Solution {
public:
    struct TreeNode { // @21
        int val; // @22
        TreeNode *left = nullptr, *right = nullptr; // @23 左、右孩子用独立指针表示，空孩子指向 nullptr
        explicit TreeNode(int x) : val(x) {} // @24
    };
    vector<int> postorderTraversal(TreeNode* root) { // @5
        vector<int> ans; // @6 通过引用传给每层递归，逐个追加节点值
        dfs(root, ans); // @7
        return ans; // @8
    }
    
private:
    void dfs(TreeNode* node, vector<int>& ans) { // @11
        if (node == nullptr) { // @12
            return; // @13
        }
        dfs(node->left, ans); // @15
        dfs(node->right, ans); // @16
        ans.push_back(node->val); // @17
        return; // @18
    }
    
    deque<TreeNode> nodes; // 从尾部增加元素时已有节点的地址保持稳定，容器负责释放内存
public:
    TreeNode* tree(const vector<string>& data) { // @27
        if (data.empty()) return nullptr; // @28
        if (data[0] == "null" && data.size() == 1) return nullptr; // @29
        TreeNode* root = &nodes.emplace_back(stoi(data[0])); // @30
        queue<TreeNode*> q; // @31
        q.push(root); // @32
        size_t i = 1; // @33
        while (i < data.size()) { // @34
            if (q.empty()) throw invalid_argument("空节点不能再挂孩子"); // @35
            TreeNode* p = q.front(); q.pop(); // @36
            if (data[i] != "null") q.push(p->left = &nodes.emplace_back(stoi(data[i]))); // @37
            ++i; // @38
            if (i < data.size() && data[i] != "null") q.push(p->right = &nodes.emplace_back(stoi(data[i]))); // @39
            ++i; // @40
        }
        return root; // @42 返回根节点指针，节点由 Solution 的 deque 持有
    }
};
%%
auto data = in.words();
in.check(data.size() <= 63, "最多 63 个树位置");
for (const auto& token : data) {
    if (token != "null") in.integer(token);
}
return s.postorderTraversal(s.tree(data));
