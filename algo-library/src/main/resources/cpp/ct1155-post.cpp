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
        vector<int> deep = {-1}; // @14
        vector<TreeNode*> answer(1,nullptr); // @15
        visit(root,0,deep,answer); // @16
        TreeNode* result = answer[0]; // @17
        return result; // @18
    }
    int visit(TreeNode* node,int depth,vector<int>& deep,vector<TreeNode*>& answer) { // @20
        if (!node) { // @21
            return depth-1; // @22
        }
        int left = visit(node->left,depth+1,deep,answer); // @24
        int right = visit(node->right,depth+1,deep,answer); // @25
        if (left == right && left >= deep[0]) { // @26
            deep[0] = left; // @27
            answer[0] = node; // @28
        }
        return max(left,right); // @30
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
