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
    vector<vector<int>> levelOrderBottom(TreeNode* root) { // @10
        vector<vector<int>> ans = vector<vector<int>>(); // @11
        if (root == nullptr) { // @12
            return ans; // @13
        }
        deque<TreeNode*> queue = deque<TreeNode*>(); // @15
        queue.push_back(root); // @16
        while (int(queue.size()) > 0) { // @17
            int size = int(queue.size()); // @18
            vector<int> level = vector<int>(); // @19
            for (int i = 0; i < size; ++i) { // @20
                TreeNode* node = queue.front(); // @21
                queue.pop_front(); // @22
                level.push_back(node->val); // @23
                if (node->left != nullptr) { // @24
                    queue.push_back(node->left); // @25
                }
                if (node->right != nullptr) { // @27
                    queue.push_back(node->right); // @28
                }
            }
            ans.push_back(level); // @31
        }
        reverse(ans.begin(), ans.end()); // @33
        return ans; // @34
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
return s.levelOrderBottom(root);
