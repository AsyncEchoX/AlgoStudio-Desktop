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
        vector<long long> sums = vector<long long>(); // @11
        long long total = collectSums(root, sums); // @12
        long long choice = sums[0]; // @13
        for (int i = 1; i < int(sums.size()) - 1; ++i) { // @14
            long long value = sums[i]; // @15
            if (std::abs(total - 2 * value) < std::abs(total - 2 * choice)) { // @16
                choice = value; // @17
            }
        }
        long long product = choice * (total - choice); // @20
        return static_cast<int>(product % 1000000007); // @21
    }

    long long collectSums(TreeNode* node, vector<long long>& sums) { // @24
        if (node == nullptr) { // @25
            return 0LL; // @26
        }
        long long first = collectSums(node->left, sums); // @28
        long long second = collectSums(node->right, sums); // @29
        long long value = first + second + node->val; // @30
        sums.push_back(value); // @31
        return value; // @32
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
