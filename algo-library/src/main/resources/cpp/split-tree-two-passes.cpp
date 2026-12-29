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
    int maxProduct(TreeNode* root) { // @10
        long long total = treeSum(root); // @11
        vector<long long> best = vector<long long>(1); // @12
        long long whole = measure(root, total, best); // @13
        return static_cast<int>(best[0] % 1000000007); // @14
    }

    long long treeSum(TreeNode* node) { // @17
        if (node == nullptr) { // @18
            return 0LL; // @19
        }
        long long left = treeSum(node->left); // @21
        long long right = treeSum(node->right); // @22
        return left + right + node->val; // @23
    }

    long long measure(TreeNode* node, long long total, vector<long long>& best) { // @26
        if (node == nullptr) { // @27
            return 0LL; // @28
        }
        long long left = measure(node->left, total, best); // @30
        long long right = measure(node->right, total, best); // @31
        long long part = left + right + node->val; // @32
        if (part < total) { // @33
            best[0] = std::max(best[0], part * (total - part)); // @34
        }
        return part; // @36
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
in.check(root != nullptr && (root->left != nullptr || root->right != nullptr), "至少需要两个节点。"s);
vector<Solution::TreeNode*> todoIn = vector<Solution::TreeNode*>();
todoIn.push_back(root);
while (int(todoIn.size()) > 0) {
    Solution::TreeNode* nodeIn = todoIn.back();
    todoIn.pop_back();
    in.check(1 <= nodeIn->val && nodeIn->val <= 10000, "节点值要在 1 至 10000 之间。"s);
    if (nodeIn->left != nullptr) {
        todoIn.push_back(nodeIn->left);
    }
    if (nodeIn->right != nullptr) {
        todoIn.push_back(nodeIn->right);
    }
}
return s.maxProduct(root);
