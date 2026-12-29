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
        vector<string> ans = vector<string>(); // @11
        vector<TreeNode*> stack = vector<TreeNode*>(); // @12
        vector<string> paths = vector<string>(); // @13
        if (root == nullptr) { // @14
            return ans; // @15
        }
        stack.push_back(root); // @17
        paths.push_back(to_string(root->val)); // @18
        while (int(stack.size()) > 0) { // @19
            TreeNode* node = stack.back(); // @20
            string path = paths.back(); // @21
            stack.pop_back(); // @22
            paths.pop_back(); // @23
            if (node->left == nullptr && node->right == nullptr) { // @24
                ans.push_back(path); // @25
            }
            if (node->right != nullptr) { // @27
                stack.push_back(node->right); // @28
                paths.push_back(path + "->"s + to_string(node->right->val)); // @29
            }
            if (node->left != nullptr) { // @31
                stack.push_back(node->left); // @32
                paths.push_back(path + "->"s + to_string(node->left->val)); // @33
            }
        }
        return ans; // @36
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
