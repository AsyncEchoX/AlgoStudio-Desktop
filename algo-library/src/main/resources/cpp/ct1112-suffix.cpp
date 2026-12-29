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
    TreeNode* increasingBST(TreeNode* root) { // @10
        TreeNode* first=visit(root,nullptr); // @11
        return first; // @12
    }
    TreeNode* visit(TreeNode* node,TreeNode* suffix) { // @14
        if (!node) { // @15
            return suffix; // @16
        }
        TreeNode* left=node->left; // @18
        node->right=visit(node->right,suffix); // @19
        node->left=nullptr; // @20
        TreeNode* first=visit(left,node); // @21
        return first; // @22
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
vector<Solution::TreeNode*> rootTodo = vector<Solution::TreeNode*>();
Solution::TreeNode* rootScan = root;
vector<Solution::TreeNode*> orig; vector<int> rootOrdered = vector<int>();
while (rootScan != nullptr || int(rootTodo.size()) > 0) {
    while (rootScan != nullptr) {
        rootTodo.push_back(rootScan);
        rootScan = rootScan->left;
    }
    rootScan = rootTodo.back();
    rootTodo.pop_back();
    in.check(int(rootOrdered.size()) == 0 || rootOrdered.back() < rootScan->val, "请输入中序严格递增的二叉搜索树。"s);
    rootOrdered.push_back(rootScan->val); orig.push_back(rootScan);
    rootScan = rootScan->right;
}
auto h=s.increasingBST(root);
vector<int> out;
for(auto v:orig){
    in.check(h==v && !h->left,"右链须按中序复用全部原节点并清空左边。");
    out.push_back(h->val);
    h=h->right;
}
in.check(!h && out==rootOrdered,"右链值或末尾不正确。");
vector<string> ans;
for(int v:out){ if(!ans.empty())ans.push_back("null"); ans.push_back(to_string(v)); }
return ans;
