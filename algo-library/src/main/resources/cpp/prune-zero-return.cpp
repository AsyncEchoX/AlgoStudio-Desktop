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
    TreeNode* pruneTree(TreeNode* root) { // @10
        TreeNode* result = pruneTreeRec(root); // @11
        return result; // @12
    }

    TreeNode* pruneTreeRec(TreeNode* root) { // @15
        if (root == nullptr) { // @16
            return nullptr; // @17
        }
        root->left = pruneTreeRec(root->left); // @19
        root->right = pruneTreeRec(root->right); // @20
        if (root->val == 0 && root->left == nullptr && root->right == nullptr) { // @21
            return nullptr; // @22
        }
        return root; // @24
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
vector<Solution::TreeNode*> todoIn = vector<Solution::TreeNode*>();
if (root != nullptr) {
    todoIn.push_back(root);
}
while (int(todoIn.size()) > 0) {
    Solution::TreeNode* nodeIn = todoIn.back();
    todoIn.pop_back();
    in.check(nodeIn->val == 0 || nodeIn->val == 1, "节点值只能是零或一。"s);
    if (nodeIn->left != nullptr) {
        todoIn.push_back(nodeIn->left);
    }
    if (nodeIn->right != nullptr) {
        todoIn.push_back(nodeIn->right);
    }
}
vector<string> result;
queue<Solution::TreeNode*> level;
level.push(s.pruneTree(root));
while (!level.empty()) {
    auto node = level.front();
    level.pop();
    if (!node) result.push_back("null");
    else {
        in.check(result.size() <= 512, "返回的结构不是树。");
        result.push_back(to_string(node->val));
        level.push(node->left);
        level.push(node->right);
    }
}
while (!result.empty() && result.back() == "null") result.pop_back();
return result;
