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
    vector<double> averageOfLevels(TreeNode* root) { // @10
        vector<double> out; // @11
        if (!root) { // @12
            return out; // @13
        }
        deque<TreeNode*> q; // @15
        q.push_back(root); // @16
        while (!q.empty()) { // @17
            int width = int(q.size()); // @18
            long long sum = 0; // @19
            for (int i = 0; i < width; i++) { // @20
                TreeNode* node = q.front(); // @21
                q.pop_front(); // 移除队首。
                sum += node->val; // @22
                if (node->left) { // @23
                    q.push_back(node->left); // @24
                }
                if (node->right) { // @26
                    q.push_back(node->right); // @27
                }
            }
            double mean = double(sum)/width; // @30
            out.push_back(mean); // @31
        }
        return out; // @33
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
return s.averageOfLevels(root);
