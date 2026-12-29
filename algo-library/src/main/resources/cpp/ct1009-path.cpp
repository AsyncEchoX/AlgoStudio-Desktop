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
        vector<string> best(1); // @11
        string path; // @12
        int leaves = visit(root,path,best); // @13
        return best[0]; // @14
    }
    int visit(TreeNode* node,string& path,vector<string>& best) { // @16
        if (!node) { // @17
            return 0; // @18
        }
        char ch = char('a'+node->val); // @20
        path.push_back(ch); // @21
        int leaves = 1; // @22
        if (!node->left && !node->right) { // @23
            string candidate(path.rbegin(),path.rend()); // @24
            if (best[0].empty() || candidate<best[0]) { // @25
                best[0] = candidate; // @26
            }
        } else { // @28
            leaves = visit(node->left,path,best); // @29
            leaves += visit(node->right,path,best); // @30
        }
        path.pop_back(); // @32
        return leaves; // @33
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
