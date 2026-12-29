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
    vector<string> binaryTreePaths(TreeNode* root) { // @10
        vector<string> path = vector<string>(); // @11
        vector<string> ans = vector<string>(); // @12
        visit(root, path, ans); // @13
        return ans; // @14
    }

    void visit(TreeNode* node, vector<string>& path, vector<string>& ans) { // @17
        if (node == nullptr) { // @18
            return; // @19
        }
        path.push_back(to_string(node->val)); // @21
        if (node->left == nullptr && node->right == nullptr) { // @22
            ans.push_back([&] { string text; for (int k = 0; k < int(path.size()); ++k) { if (k) text += "->"s; text += path[k]; } return text; }()); // @23
        } else { // @24
            visit(node->left, path, ans); // @25
            visit(node->right, path, ans); // @26
        }
        path.pop_back(); // @28
        return; // @29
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
return s.binaryTreePaths(root);
