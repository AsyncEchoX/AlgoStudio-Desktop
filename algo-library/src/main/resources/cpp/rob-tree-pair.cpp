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
    int rob(TreeNode* root) { // @10
        vector<int> dp = collect(root); // @11
        return std::max(dp[0], dp[1]); // @12
    }

    vector<int> collect(TreeNode* node) { // @15
        if (node == nullptr) { // @16
            return vector<int>{0, 0}; // @17
        }
        vector<int> left = collect(node->left); // @19
        vector<int> right = collect(node->right); // @20
        int skip = std::max(left[0], left[1]) + std::max(right[0], right[1]); // @21
        int take = node->val + left[0] + right[0]; // @22
        return vector<int>{skip, take}; // @23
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
vector<Solution::TreeNode*> nodesIn = vector<Solution::TreeNode*>();
if (root != nullptr) {
    nodesIn.push_back(root);
}
while (int(nodesIn.size()) > 0) {
    Solution::TreeNode* vIn = nodesIn.back();
    nodesIn.pop_back();
    in.check(0 <= vIn->val && vIn->val <= 10000, "金额应在零到一万之间。"s);
    if (vIn->left != nullptr) {
        nodesIn.push_back(vIn->left);
    }
    if (vIn->right != nullptr) {
        nodesIn.push_back(vIn->right);
    }
}
return s.rob(root);
