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
        unordered_map<TreeNode*, int> memo = unordered_map<TreeNode*, int>(); // @11
        int result = best(root, memo); // @12
        return result; // @13
    }

    int best(TreeNode* node, unordered_map<TreeNode*, int>& memo) { // @16
        if (node == nullptr) { // @17
            return 0; // @18
        }
        if (memo.contains(node)) { // @20
            return memo[node]; // @21
        }
        int take = node->val; // @23
        if (node->left != nullptr) { // @24
            take += best(node->left->left, memo); // @25
            take += best(node->left->right, memo); // @26
        }
        if (node->right != nullptr) { // @28
            take += best(node->right->left, memo); // @29
            take += best(node->right->right, memo); // @30
        }
        int skip = best(node->left, memo); // @32
        skip += best(node->right, memo); // @33
        memo[node] = std::max(skip, take); // @34
        return memo[node]; // @35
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
