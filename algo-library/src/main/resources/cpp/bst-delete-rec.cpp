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
    TreeNode* deleteNode(TreeNode* root, int key) { // @10
        TreeNode* result = deleteNodeRec(root, key); // @11
        return result; // @12
    }

    TreeNode* deleteNodeRec(TreeNode* root, int key) { // @15
        if (root == nullptr) { // @16
            return nullptr; // @17
        }
        if (key < root->val) { // @19
            root->left = deleteNodeRec(root->left, key); // @20
            return root; // @21
        }
        if (key > root->val) { // @23
            root->right = deleteNodeRec(root->right, key); // @24
            return root; // @25
        }
        if (root->left == nullptr) { // @27
            return root->right; // @28
        }
        if (root->right == nullptr) { // @30
            return root->left; // @31
        }
        TreeNode* nextNode = root->right; // @33
        while (nextNode->left != nullptr) { // @34
            nextNode = nextNode->left; // @35
        }
        root->val = nextNode->val; // @37
        root->right = deleteNodeRec(root->right, nextNode->val); // @38
        return root; // @39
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
auto key = in.num();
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
vector<string> result;
queue<Solution::TreeNode*> level;
level.push(s.deleteNode(root, key));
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
