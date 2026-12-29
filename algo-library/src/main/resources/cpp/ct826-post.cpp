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
    int largestBSTSubtree(TreeNode* root) { // @10
        vector<int> best(1); // @11
        visit(root,best); // @12
        return best[0]; // @13
    }
    vector<int> visit(TreeNode* node,vector<int>& best) { // @15
        if (!node) { // @16
            return {INT_MAX,INT_MIN,0}; // @17
        }
        auto left = visit(node->left,best); // @19
        auto right = visit(node->right,best); // @20
        int x = node->val; // @21
        if (left[1] >= x || right[0] <= x) { // @22
            return {INT_MIN,INT_MAX,0}; // @23
        }
        int count = left[2]+right[2]+1; // @25
        best[0] = max(best[0],count); // @26
        return {min(x,left[0]),max(x,right[1]),count}; // @27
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
for (const auto& token : rootTokens) if (token != "null") in.range(in.integer(token), -10000, 10000);
return s.largestBSTSubtree(root);
