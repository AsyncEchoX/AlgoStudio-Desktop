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
    int longestUnivaluePath(TreeNode* root) { // @10
        if (root == nullptr) { // @11
            return 0; // @12
        }
        vector<TreeNode*> stack = vector<TreeNode*>(); // @14
        vector<TreeNode*> order = vector<TreeNode*>(); // @15
        stack.push_back(root); // @16
        while (int(stack.size()) > 0) { // @17
            TreeNode* node = stack.back(); // @18
            stack.pop_back(); // @19
            order.push_back(node); // @20
            if (node->left != nullptr) { // @21
                stack.push_back(node->left); // @22
            }
            if (node->right != nullptr) { // @24
                stack.push_back(node->right); // @25
            }
        }
        unordered_map<TreeNode*, int> arm = unordered_map<TreeNode*, int>(); // @28
        int best = 0; // @29
        for (int i = int(order.size()) - 1; i > -1; --i) { // @30
            TreeNode* node = order[i]; // @31
            int left = 0; // @32
            int right = 0; // @33
            if (node->left != nullptr && node->left->val == node->val) { // @34
                left = arm[node->left] + 1; // @35
            }
            if (node->right != nullptr && node->right->val == node->val) { // @37
                right = arm[node->right] + 1; // @38
            }
            best = std::max(best, left + right); // @40
            arm[node] = std::max(left, right); // @41
        }
        return best; // @43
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
return s.longestUnivaluePath(root);
