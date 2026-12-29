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
    vector<vector<int>> verticalTraversal(TreeNode* root) { // @10
        vector<vector<int>> items; // @11
        visit(root, 0, 0, items); // @12
        sort(items.begin(), items.end()); // @13
        vector<vector<int>> result; // @14
        int last = 0; // @15
        for (const auto& item : items) { // @16
            if (result.empty() || item[0] != last) { // @17
                result.emplace_back(); // @18
                last = item[0]; // @19
            }
            result.back().push_back(item[2]); // @21
        }
        return result; // @23
    }

    void visit(TreeNode* node, int col, int row, vector<vector<int>>& items) { // @26
        if (!node) { // @27
            return; // @28
        }
        items.push_back({col, row, node->val}); // @30
        visit(node->left, col - 1, row + 1, items); // @31
        visit(node->right, col + 1, row + 1, items); // @32
        return; // @33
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
for (const auto& token : rootTokens) if (token != "null") in.range(in.integer(token), 0, 1000);
return s.verticalTraversal(root);
