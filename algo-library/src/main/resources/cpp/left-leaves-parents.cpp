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
    long long sumOfLeftLeaves(TreeNode* root) { // @10
        long long total = 0LL; // @11
        deque<TreeNode*> queue = deque<TreeNode*>(); // @12
        if (root != nullptr) { // @13
            queue.push_back(root); // @14
        }
        while (int(queue.size()) > 0) { // @16
            TreeNode* node = queue.front(); // @17
            queue.pop_front(); // @18
            TreeNode* left = node->left; // @19
            if (left != nullptr) { // @20
                if (left->left == nullptr && left->right == nullptr) { // @21
                    total += left->val; // @22
                } else { // @23
                    queue.push_back(left); // @24
                }
            }
            if (node->right != nullptr) { // @27
                queue.push_back(node->right); // @28
            }
        }
        return total; // @31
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
return s.sumOfLeftLeaves(root);
