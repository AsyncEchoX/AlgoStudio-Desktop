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
    bool findTarget(TreeNode* root, int k) { // @10
        vector<int> a; // @11
        visit(root, a); // @12
        int i = 0, j = int(a.size()) - 1; // @13
        while (i < j) { // @14
            long long sum = 1LL * a[i] + a[j]; // @15
            if (sum == k) { // @16
                return true; // @17
            }
            if (sum < k) { // @19
                i++; // @20
            } else { // @21
                j--; // @22
            }
        }
        return false; // @25
    }

    void visit(TreeNode* node, vector<int>& a) { // @28
        if (!node) { // @29
            return; // @30
        }
        visit(node->left, a); // @32
        a.push_back(node->val); // @33
        visit(node->right, a); // @34
        return; // @35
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

return s.findTarget(root, in.num());
