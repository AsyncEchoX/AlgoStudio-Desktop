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
    TreeNode* convertBST(TreeNode* root) { // @10
        vector<int> total{0}; // @11
        visit(root, total); // @12
        return root; // @13
    }

    void visit(TreeNode* node, vector<int>& total) { // @16
        if (!node) { // @17
            return; // @18
        }
        visit(node->right, total); // @20
        total[0] += node->val; // @21
        node->val = total[0]; // @22
        visit(node->left, total); // @23
        return; // @24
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
stack<Solution::TreeNode*> path;
auto cur = root;
int prev = -10001;
while (cur || !path.empty()) {
    while (cur) {
        path.push(cur);
        cur = cur->left;
    }
    cur = path.top();
    path.pop();
    in.check(prev < cur->val && cur->val <= 10000, "要求键在 -10000 至 10000 之间且中序严格递增。");
    prev = cur->val;
    cur = cur->right;
}
vector<string> result;
queue<Solution::TreeNode*> level;
level.push(s.convertBST(root));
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
