class Solution {
public:
    struct TreeNode { // @5
        int val; // @6
        TreeNode* left = nullptr, *right = nullptr; // @7
        explicit TreeNode(int val) : val(val) {} // @8
    };
    deque<TreeNode> pool; // 由解法对象管理节点的生命周期，向末尾添加不会使已有指针失效。
    TreeNode* makeTreeNode(int val) { // 在节点池中构造节点。
        pool.emplace_back(val); // 就地保存新节点。
        return &pool.back(); // 返回新节点的稳定地址。
    }
    vector<vector<int>> verticalOrder(TreeNode* root) { // @10
        vector<vector<int>> result; // @11
        if (!root) { // @12
            return result; // @13
        }
        vector<TreeNode*> nodes; // @15
        vector<int> cols; // @16
        nodes.push_back(root); // @17
        cols.push_back(0); // @18
        int lo = 0, hi = 0; // @19
        unordered_map<int, vector<int>> buckets; // @20
        for (int i = 0; i < int(nodes.size()); i++) { // @21
            auto node = nodes[i]; // @22
            int col = cols[i]; // @23
            buckets[col].push_back(node->val); // @24
            lo = min(lo, col); // @25
            hi = max(hi, col); // @26
            if (node->left) { // @27
                nodes.push_back(node->left); // @28
                cols.push_back(col - 1); // @29
            }
            if (node->right) { // @31
                nodes.push_back(node->right); // @32
                cols.push_back(col + 1); // @33
            }
        }
        for (int c = lo; c <= hi; c++) { // @36
            result.push_back(buckets[c]); // @37
        }
        return result; // @39
    }
};
%%
auto rootTokens = in.words();
in.check(rootTokens.size() <= 63, "每棵树最多 63 个位置。");
Solution::TreeNode* root = rootTokens.empty() || rootTokens[0] == "null" ? nullptr : s.makeTreeNode(in.integer(rootTokens[0]));
queue<Solution::TreeNode*> rootQueue;
if (root) rootQueue.push(root);
int rootIndex = 1;
while (rootIndex < int(rootTokens.size()) && !rootQueue.empty()) {
    auto rootParent = rootQueue.front();
    rootQueue.pop();
    for (int rootSide = 0; rootSide < 2 && rootIndex < int(rootTokens.size()); ++rootSide) {
        string rootToken = rootTokens[rootIndex++];
        if (rootToken == "null") continue;
        auto rootChild = s.makeTreeNode(in.integer(rootToken));
        if (rootSide == 0) rootParent->left = rootChild;
        else rootParent->right = rootChild;
        rootQueue.push(rootChild);
    }
}
while (rootIndex < int(rootTokens.size())) in.check(rootTokens[rootIndex++] == "null", "树中有节点缺少父节点。");
for (const auto& token : rootTokens) if (token != "null") in.range(in.integer(token), -1000, 1000);
return s.verticalOrder(root);
