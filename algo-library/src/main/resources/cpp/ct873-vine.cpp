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
    TreeNode* balanceBST(TreeNode* root) { // @10
        TreeNode* head = makeTreeNode(0); // @11
        head->right = root; // @12
        TreeNode* tail = head; // @13
        int n = 0; // @14
        while (tail->right) { // @15
            TreeNode* x = tail->right; // @16
            if (!x->left) { // @17
                tail = x; // @18
                n++; // @19
            } else { // @20
                TreeNode* y = x->left; // @21
                x->left = y->right; // @22
                y->right = x; // @23
                tail->right = y; // @24
            }
        }
        TreeNode* answer = visit(head,n); // @27
        return answer; // @28
    }
    TreeNode* visit(TreeNode* head,int n) { // @30
        if (n==0) { // @31
            return nullptr; // @32
        }
        int half = n/2; // @34
        TreeNode* left = visit(head,half); // @35
        TreeNode* node = head->right; // @36
        head->right = node->right; // @37
        node->left = left; // @38
        node->right = visit(head,n-half-1); // @39
        return node; // @40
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
stack<Solution::TreeNode*> path;
auto cur = root;
int prev = -10001;
while (cur || !path.empty()) {
    while (cur) {
        path.push(cur);
        cur = cur->left;
    }
    cur = path.top();
    path.pop();
    in.check(prev < cur->val && cur->val <= 10000, "要求键在 -10000 至 10000 之间且中序严格递增。");
    prev = cur->val;
    cur = cur->right;
}
vector<string> result;
queue<Solution::TreeNode*> level;
level.push(s.balanceBST(root));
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
