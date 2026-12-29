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
    string tree2str(TreeNode* root) { // @10
        string out; // @11
        if (!root) { // @12
            return ""; // @13
        }
        vector<TreeNode*> stack; // @15
        unordered_set<TreeNode*> seen; // @16
        stack.push_back(root); // @17
        while (!stack.empty()) { // @18
            auto node = stack.back(); // @19
            if (seen.count(node)) { // @20
                stack.pop_back(); // @21
                out += ")"; // @22
            } else { // @23
                seen.insert(node); // @24
                out += "("+to_string(node->val); // @25
                if (node->right) { // @26
                    if (!node->left) { // @27
                        out += "()"; // @28
                    }
                    stack.push_back(node->right); // @30
                }
                if (node->left) { // @32
                    stack.push_back(node->left); // @33
                }
            }
        }
        return out.substr(1,out.size()-2); // @37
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
for (const auto& token : rootTokens) if (token != "null") in.range(in.integer(token), -1000, 1000);
return s.tree2str(root);
