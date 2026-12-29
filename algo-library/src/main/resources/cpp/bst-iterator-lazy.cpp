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
    vector<string> iterate(TreeNode* root, vector<string>& ops) { // @10
        vector<TreeNode*> stack = vector<TreeNode*>(); // @11
        TreeNode* cur = root; // @12
        while (cur != nullptr) { // @13
            stack.push_back(cur); // @14
            cur = cur->left; // @15
        }
        vector<string> result = vector<string>(); // @17
        for (const auto& cmd : ops) { // @18
            if (cmd == "hasNext"s) { // @19
                result.push_back(int(stack.size()) > 0 ? "true"s : "false"s); // @20
            } else { // @21
                TreeNode* node = stack.back(); // @22
                stack.pop_back(); // @23
                result.push_back(to_string(node->val)); // @24
                cur = node->right; // @25
                while (cur != nullptr) { // @26
                    stack.push_back(cur); // @27
                    cur = cur->left; // @28
                }
            }
        }
        return result; // @32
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
auto ops = in.words();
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
in.check(int(ops.size()) <= 72, "指令数不能超过 72。"s);
int usedIn = 0;
for (const auto& cmdIn : ops) {
    in.check(cmdIn == "next"s || cmdIn == "hasNext"s, "支持 next 与 hasNext。"s);
    if (cmdIn == "next"s) {
        usedIn += 1;
        in.check(usedIn <= int(ordered.size()), "next 之前应有可用节点。"s);
    }
}
return s.iterate(root, ops);
