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
    int largestBSTSubtree(TreeNode* root) { // @10
        int best = 0; // @11
        vector<TreeNode*> roots; // @12
        if (root) { // @13
            roots.push_back(root); // @14
        }
        while (!roots.empty()) { // @16
            auto cur = roots.back(); // @17
            roots.pop_back(); // 删除已取根。
            if (cur->right) { // @18
                roots.push_back(cur->right); // @19
            }
            if (cur->left) { // @21
                roots.push_back(cur->left); // @22
            }
            vector<TreeNode*> stack; // @24
            int prev = -10001, total = 0; // @25
            bool ok = true; // @26
            while (cur || !stack.empty()) { // @27
                while (cur) { // @28
                    stack.push_back(cur); // @29
                    cur = cur->left; // @30
                }
                cur = stack.back(); // @32
                stack.pop_back(); // 删除栈顶。
                if (cur->val <= prev) { // @33
                    ok = false; // @34
                }
                prev = cur->val; // @36
                total += 1; // @37
                cur = cur->right; // @38
            }
            if (ok) { // @40
                best = max(best,total); // @41
            }
        }
        return best; // @44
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
for (const auto& token : rootTokens) if (token != "null") in.range(in.integer(token), -10000, 10000);
return s.largestBSTSubtree(root);
