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
    vector<int> levelOrder(TreeNode* root) { // @10
        vector<int> out; // @11
        if (!root) { // @12
            return out; // @13
        }
        vector<vector<int>> rows; // @15
        visit(root,0,rows); // @16
        for (const auto& row:rows) { // @17
            out.insert(out.end(),row.begin(),row.end()); // @18
        }
        return out; // @20
    }
    int visit(TreeNode* node,int depth,vector<vector<int>>& rows) { // @22
        if (!node) { // @23
            return 0; // @24
        }
        if (depth==int(rows.size())) { // @26
            rows.emplace_back(); // @27
        }
        rows[depth].push_back(node->val); // @29
        int l=visit(node->left,depth+1,rows); // @30
        int r=visit(node->right,depth+1,rows); // @31
        return l+r+1; // @32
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
return s.levelOrder(root);
