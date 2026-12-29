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
    TreeNode* recoverTree(TreeNode* root) { // @10
        TreeNode* first = nullptr; // @11
        TreeNode* second = nullptr; // @12
        TreeNode* prev = nullptr; // @13
        TreeNode* cur = root; // @14
        vector<TreeNode*> stack = vector<TreeNode*>(); // @15
        while (cur != nullptr || int(stack.size()) > 0) { // @16
            while (cur != nullptr) { // @17
                stack.push_back(cur); // @18
                cur = cur->left; // @19
            }
            cur = stack.back(); // @21
            stack.pop_back(); // @22
            if (prev != nullptr && prev->val > cur->val) { // @23
                if (first == nullptr) { // @24
                    first = prev; // @25
                }
                second = cur; // @27
            }
            prev = cur; // @29
            cur = cur->right; // @30
        }
        int tmp = first->val; // @32
        first->val = second->val; // @33
        second->val = tmp; // @34
        return root; // @35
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
vector<Solution::TreeNode*> pending = vector<Solution::TreeNode*>();
Solution::TreeNode* scan = root;
vector<int> values = vector<int>();
while (scan != nullptr || int(pending.size()) > 0) {
    while (scan != nullptr) {
        pending.push_back(scan);
        scan = scan->left;
    }
    scan = pending.back();
    pending.pop_back();
    values.push_back(scan->val);
    scan = scan->right;
}
vector<int> sortedValues = values;
sort(sortedValues.begin(), sortedValues.end());
int bad = 0;
for (int idx = 0; idx < int(values.size()); ++idx) {
    if (idx > 0) {
        in.check(sortedValues[idx] > sortedValues[idx - 1], "节点值不能重复。"s);
    }
    if (values[idx] != sortedValues[idx]) {
        bad += 1;
    }
}
in.check(bad == 2, "必须恰好有两个节点交换了数值。"s);
vector<string> result;
queue<Solution::TreeNode*> level;
level.push(s.recoverTree(root));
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
