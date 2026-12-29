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
    TreeNode* sufficientSubset(TreeNode* root, int limit) { // @10
        TreeNode* kept=visit(root,limit); // @11
        return kept; // @12
    }
    TreeNode* visit(TreeNode* root, int limit) { // @14
        if (!root) { // @15
            return nullptr; // @16
        }
        if (!root->left && !root->right) { // @18
            return root->val>=limit ? root : nullptr; // @19
        }
        int need=limit-root->val; // @21
        root->left=visit(root->left,need); // @22
        root->right=visit(root->right,need); // @23
        if (!root->left && !root->right) { // @24
            return nullptr; // @25
        }
        return root; // @27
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
for (const auto& token : rootTokens) if (token != "null") in.range(in.integer(token), -100000, 100000);
int limit=in.range(in.num(),-1000000,1000000); auto result=s.sufficientSubset(root,limit);
vector<string> out;
vector<Solution::TreeNode*> nodes{result};
for(size_t i=0;i<nodes.size();i++) {
    auto v=nodes[i];
    out.push_back(v ? to_string(v->val) : "null");
    if(v) {
        nodes.push_back(v->left);
        nodes.push_back(v->right);
    }
}
while(!out.empty() && out.back()=="null") out.pop_back();
return out;
