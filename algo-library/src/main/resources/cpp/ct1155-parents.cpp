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
    TreeNode* subtreeWithAllDeepest(TreeNode* root) { // @10
        if (!root) { // @11
            return nullptr; // @12
        }
        unordered_map<TreeNode*,TreeNode*> parent; // @14
        deque<TreeNode*> q; // @15
        q.push_back(root); // @16
        TreeNode *first = root, *last = root; // @17
        while (!q.empty()) { // @18
            int width = int(q.size()); // @19
            first = q.front(); // @20
            last = q.back(); // @21
            for (int i = 0; i < width; i++) { // @22
                TreeNode* node = q.front(); // @23
                q.pop_front(); // 移除队首。
                if (node->left) { // @24
                    parent[node->left] = node; // @25
                    q.push_back(node->left); // @26
                }
                if (node->right) { // @28
                    parent[node->right] = node; // @29
                    q.push_back(node->right); // @30
                }
            }
        }
        while (first != last) { // @34
            first = parent.at(first); // @35
            last = parent.at(last); // @36
        }
        return first; // @38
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
vector<string> result;
queue<Solution::TreeNode*> level;
level.push(s.subtreeWithAllDeepest(root));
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
