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
    TreeNode* roundTrip(TreeNode* root) { // @10
        string encoded = serialize(root); // @11
        TreeNode* result = deserialize(encoded); // @12
        return result; // @13
    }

    string serialize(TreeNode* root) { // @16
        vector<string> parts; // @17
        vector<TreeNode*> todo; // @18
        if (root) { // @19
            todo.push_back(root); // @20
        }
        while (!todo.empty()) { // @22
            TreeNode* node = todo.back(); // @23
            todo.pop_back(); // 已保存节点地址，移除栈顶。
            parts.push_back(to_string(node->val)); // @24
            if (node->right) { // @25
                todo.push_back(node->right); // @26
            }
            if (node->left) { // @28
                todo.push_back(node->left); // @29
            }
        }
        return accumulate(parts.begin(), parts.end(), string{}, [](string s, const string& key) { if (!s.empty()) s += ' '; s += key; return s; }); // @32
    }

    TreeNode* deserialize(const string& encoded) { // @35
        if (encoded.empty()) { // @36
            return nullptr; // @37
        }
        istringstream stream(encoded); // @39
        vector<string> parts{istream_iterator<string>(stream), istream_iterator<string>()}; // 读取每个独立的键。
        vector<int> pos(1, 0); // @40
        TreeNode* root = build(parts, pos, -1, 10001); // @41
        return root; // @42
    }

    TreeNode* build(const vector<string>& parts, vector<int>& pos, int low, int high) { // @45
        if (pos[0] == int(parts.size())) { // @46
            return nullptr; // @47
        }
        int key = stoi(parts[pos[0]]); // @49
        if (key <= low || key >= high) { // @50
            return nullptr; // @51
        }
        pos[0]++; // @53
        TreeNode* node = makeTreeNode(key); // @54
        node->left = build(parts, pos, low, key); // @55
        node->right = build(parts, pos, key, high); // @56
        return node; // @57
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
int prev = -1;
while (cur || !path.empty()) {
    while (cur) {
        path.push(cur);
        cur = cur->left;
    }
    cur = path.top();
    path.pop();
    in.check(prev < cur->val && cur->val <= 10000, "要求键在 0 至 10000 之间且中序严格递增。");
    prev = cur->val;
    cur = cur->right;
}
vector<string> result;
queue<Solution::TreeNode*> level;
level.push(s.roundTrip(root));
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
