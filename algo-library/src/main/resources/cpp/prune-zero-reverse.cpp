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
        if (root == nullptr) { // @11
            return nullptr; // @12
        }
        vector<TreeNode*> order = vector<TreeNode*>(); // @14
        order.push_back(root); // @15
        int i = 0; // @16
        while (i < int(order.size())) { // @17
            TreeNode* node = order[i]; // @18
            if (node->left != nullptr) { // @19
                order.push_back(node->left); // @20
            }
            if (node->right != nullptr) { // @22
                order.push_back(node->right); // @23
            }
            i += 1; // @25
        }
        for (int j = int(order.size()) - 1; j > -1; --j) { // @27
            TreeNode* node = order[j]; // @28
            TreeNode* left = node->left; // @29
            TreeNode* right = node->right; // @30
            if (left != nullptr && left->val == 0 && left->left == nullptr && left->right == nullptr) { // @31
                node->left = nullptr; // @32
            }
            if (right != nullptr && right->val == 0 && right->left == nullptr && right->right == nullptr) { // @34
                node->right = nullptr; // @35
            }
        }
        if (root->val == 0 && root->left == nullptr && root->right == nullptr) { // @38
            return nullptr; // @39
        }
        return root; // @41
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
