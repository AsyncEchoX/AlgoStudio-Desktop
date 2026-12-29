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
        vector<string> parts = vector<string>(); // @17
        emit(root, parts); // @18
        return [&] { string text; for (int k = 0; k < int(parts.size()); ++k) { if (k) text += ","s; text += parts[k]; } return text; }(); // @19
    }

    void emit(TreeNode* node, vector<string>& parts) { // @22
        if (node == nullptr) { // @23
            parts.push_back("#"s); // @24
            return; // @25
        }
        parts.push_back(to_string(node->val)); // @27
        emit(node->left, parts); // @28
        emit(node->right, parts); // @29
        return; // @30
    }

    TreeNode* deserialize(const string& encoded) { // @33
        vector<string> parts = [&] { vector<string> parts; size_t start = 0; for (size_t end = 0; end <= encoded.size(); ++end) if (end == encoded.size() || encoded[end] == ","s[0]) { parts.push_back(encoded.substr(start, end - start)); start = end + 1; } return parts; }(); // @34
        vector<int> pos = vector<int>(1); // @35
        TreeNode* root = readNode(parts, pos); // @36
        return root; // @37
    }

    TreeNode* readNode(vector<string>& parts, vector<int>& pos) { // @40
        string token = parts[pos[0]]; // @41
        pos[0] += 1; // @42
        if (token == "#"s) { // @43
            return nullptr; // @44
        }
        TreeNode* node = makeTreeNode(stoi(token)); // @46
        node->left = readNode(parts, pos); // @47
        node->right = readNode(parts, pos); // @48
        return node; // @49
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
