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
    vector<int> flatten(TreeNode* root) { // @10
        vector<TreeNode*> stack = vector<TreeNode*>(); // @11
        vector<int> ans = vector<int>(); // @12
        if (root != nullptr) { // @13
            stack.push_back(root); // @14
        }
        TreeNode* prev = nullptr; // @16
        while (int(stack.size()) > 0) { // @17
            TreeNode* node = stack.back(); // @18
            stack.pop_back(); // @19
            if (node->right != nullptr) { // @20
                stack.push_back(node->right); // @21
            }
            if (node->left != nullptr) { // @23
                stack.push_back(node->left); // @24
            }
            node->left = nullptr; // @26
            node->right = nullptr; // @27
            if (prev != nullptr) { // @28
                prev->right = node; // @29
            }
            prev = node; // @31
        }
        TreeNode* cur = root; // @33
        while (cur != nullptr) { // @34
            ans.push_back(cur->val); // @35
            cur = cur->right; // @36
        }
        return ans; // @38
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
return s.flatten(root);
