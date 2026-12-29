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
    int minDepth(TreeNode* root) { // @10
        if (root == nullptr) { // @11
            return 0; // @12
        }
        deque<TreeNode*> queue = deque<TreeNode*>(); // @14
        queue.push_back(root); // @15
        int depth = 0; // @16
        while (int(queue.size()) > 0) { // @17
            int size = int(queue.size()); // @18
            depth += 1; // @19
            for (int i = 0; i < size; ++i) { // @20
                TreeNode* node = queue.front(); // @21
                queue.pop_front(); // @22
                if (node->left == nullptr && node->right == nullptr) { // @23
                    return depth; // @24
                }
                if (node->left != nullptr) { // @26
                    queue.push_back(node->left); // @27
                }
                if (node->right != nullptr) { // @29
                    queue.push_back(node->right); // @30
                }
            }
        }
        return depth; // @34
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
return s.minDepth(root);
