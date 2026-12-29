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
    bool isCompleteTree(TreeNode* root) { // @10
        if (root == nullptr) { // @11
            return true; // @12
        }
        deque<TreeNode*> queue = deque<TreeNode*>(); // @14
        queue.push_back(root); // @15
        bool gap = false; // @16
        while (int(queue.size()) > 0) { // @17
            TreeNode* node = queue.front(); // @18
            queue.pop_front(); // @19
            for (int side = 0; side < 2; ++side) { // @20
                TreeNode* child = side == 0 ? node->left : node->right; // @21
                if (child == nullptr) { // @22
                    gap = true; // @23
                } else { // @24
                    if (gap) { // @25
                        return false; // @26
                    }
                    queue.push_back(child); // @28
                }
            }
        }
        return true; // @32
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
return s.isCompleteTree(root);
