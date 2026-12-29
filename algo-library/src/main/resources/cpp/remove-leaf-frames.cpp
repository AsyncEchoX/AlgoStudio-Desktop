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
    TreeNode* removeLeafNodes(TreeNode* root, int target) { // @10
        TreeNode* dummy = makeTreeNode(0); // @11
        dummy->left = root; // @12
        vector<TreeNode*> stack = vector<TreeNode*>(); // @13
        vector<bool> closing = vector<bool>(); // @14
        stack.push_back(dummy); // @15
        closing.push_back(false); // @16
        while (int(stack.size()) > 0) { // @17
            TreeNode* node = stack.back(); // @18
            stack.pop_back(); // @19
            bool ready = closing.back(); // @20
            closing.pop_back(); // @21
            TreeNode* left = node->left; // @22
            TreeNode* right = node->right; // @23
            if (!ready) { // @24
                stack.push_back(node); // @25
                closing.push_back(true); // @26
                if (right != nullptr) { // @27
                    stack.push_back(right); // @28
                    closing.push_back(false); // @29
                }
                if (left != nullptr) { // @31
                    stack.push_back(left); // @32
                    closing.push_back(false); // @33
                }
            } else { // @35
                if (left != nullptr && left->val == target && left->left == nullptr && left->right == nullptr) { // @36
                    node->left = nullptr; // @37
                }
                if (right != nullptr && right->val == target && right->left == nullptr && right->right == nullptr) { // @39
                    node->right = nullptr; // @40
                }
            }
        }
        return dummy->left; // @44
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
auto target = in.num();
in.check(-1000000 <= target && target <= 1000000, "target 取值为 -1000000 至 1000000。"s);
vector<string> result;
queue<Solution::TreeNode*> level;
level.push(s.removeLeafNodes(root, target));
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
