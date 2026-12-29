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
    int countNodes(TreeNode* root) { // @10
        int total = 0; // @11
        TreeNode* cur = root; // @12
        while (cur != nullptr) { // @13
            int a = leftHeight(cur->left); // @14
            int b = leftHeight(cur->right); // @15
            if (a == b) { // @16
                total += 1 << a; // @17
                cur = cur->right; // @18
            } else { // @19
                total += 1 << b; // @20
                cur = cur->left; // @21
            }
        }
        return total; // @24
    }

    int leftHeight(TreeNode* node) { // @27
        int height = 0; // @28
        while (node != nullptr) { // @29
            height += 1; // @30
            node = node->left; // @31
        }
        return height; // @33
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
deque<Solution::TreeNode*> pending = deque<Solution::TreeNode*>();
if (root != nullptr) {
    pending.push_back(root);
}
bool gapIn = false;
while (int(pending.size()) > 0) {
    Solution::TreeNode* nodeIn = pending.front();
    pending.pop_front();
    for (int sideIn = 0; sideIn < 2; ++sideIn) {
        Solution::TreeNode* itemIn = sideIn == 0 ? nodeIn->left : nodeIn->right;
        if (itemIn == nullptr) {
            gapIn = true;
        } else {
            in.check(!gapIn, "输入必须是完全二叉树，层序不能有空洞。"s);
            pending.push_back(itemIn);
        }
    }
}
return s.countNodes(root);
