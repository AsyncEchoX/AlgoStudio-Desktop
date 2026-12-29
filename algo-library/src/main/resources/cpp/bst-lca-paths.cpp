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
    int lowestCommonAncestor(TreeNode* root, int p, int q) { // @10
        vector<TreeNode*> first = pathTo(root, p); // @11
        vector<TreeNode*> second = pathTo(root, q); // @12
        TreeNode* ancestor = root; // @13
        for (int i = 0; i < std::min(int(first.size()), int(second.size())); ++i) { // @14
            if (first[i] != second[i]) { // @15
                break; // @16
            }
            ancestor = first[i]; // @18
        }
        return ancestor->val; // @20
    }

    vector<TreeNode*> pathTo(TreeNode* root, int target) { // @23
        vector<TreeNode*> path = vector<TreeNode*>(); // @24
        TreeNode* node = root; // @25
        while (node != nullptr) { // @26
            path.push_back(node); // @27
            if (node->val == target) { // @28
                break; // @29
            }
            node = target < node->val ? node->left : node->right; // @31
        }
        return path; // @33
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
auto p = in.num();
auto q = in.num();
vector<Solution::TreeNode*> todo = vector<Solution::TreeNode*>();
Solution::TreeNode* scan = root;
vector<int> ordered = vector<int>();
while (scan != nullptr || int(todo.size()) > 0) {
    while (scan != nullptr) {
        todo.push_back(scan);
        scan = scan->left;
    }
    scan = todo.back();
    todo.pop_back();
    in.check(int(ordered.size()) == 0 || ordered.back() < scan->val, "请输入中序严格递增的二叉搜索树。"s);
    ordered.push_back(scan->val);
    scan = scan->right;
}
bool hasP = false;
bool hasQ = false;
for (int vIn : ordered) {
    hasP = hasP || p == vIn;
    hasQ = hasQ || q == vIn;
}
in.check(p != q && hasP && hasQ, "两个目标必须不同且都在树中。"s);
return s.lowestCommonAncestor(root, p, q);
