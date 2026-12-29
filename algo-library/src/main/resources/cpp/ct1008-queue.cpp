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
    int sumRootToLeaf(TreeNode* root) { // @10
        int sum = 0; // @11
        deque<TreeNode*> q; // @12
        deque<int> values; // @13
        if (root) { // @14
            q.push_back(root); // @15
            values.push_back(root->val); // @16
        }
        while (!q.empty()) { // @18
            auto node = q.front(); q.pop_front(); // @19
            int value = values.front(); values.pop_front(); // @20
            if (!node->left && !node->right) { // @21
                sum += value; // @22
            }
            if (node->left) { // @24
                q.push_back(node->left); // @25
                values.push_back(2*value+node->left->val); // @26
            }
            if (node->right) { // @28
                q.push_back(node->right); // @29
                values.push_back(2*value+node->right->val); // @30
            }
        }
        return sum; // @33
    }
};
%%
auto rootTokens = in.words();
in.check(rootTokens.size() <= 31, "每棵树最多 31 个位置。");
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
for (const auto& token : rootTokens) if (token != "null") in.range(in.integer(token), 0, 1);
return s.sumRootToLeaf(root);
