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
    string smallestFromLeaf(TreeNode* root) { // @10
        string best; // @11
        unordered_map<TreeNode*,TreeNode*> parent; // @12
        deque<TreeNode*> q; // @13
        if (root) { // @14
            parent[root] = nullptr; // @15
            q.push_back(root); // @16
        }
        while (!q.empty()) { // @18
            auto node = q.front(); q.pop_front(); // @19
            if (!node->left && !node->right) { // @20
                auto cur = node; // @21
                string text; // @22
                while (cur) { // @23
                    text.push_back(char('a'+cur->val)); // @24
                    cur = parent.at(cur); // @25
                }
                string candidate = text; // @27
                if (best.empty() || candidate<best) { // @28
                    best = candidate; // @29
                }
            }
            if (node->left) { // @32
                parent[node->left] = node; // @33
                q.push_back(node->left); // @34
            }
            if (node->right) { // @36
                parent[node->right] = node; // @37
                q.push_back(node->right); // @38
            }
        }
        return best; // @41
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
for (const auto& token : rootTokens) if (token != "null") in.range(in.integer(token), 0, 25);
return s.smallestFromLeaf(root);
