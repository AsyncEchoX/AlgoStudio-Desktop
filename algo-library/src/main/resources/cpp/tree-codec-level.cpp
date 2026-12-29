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
        vector<TreeNode*> queue = vector<TreeNode*>(); // @17
        queue.push_back(root); // @18
        vector<string> parts = vector<string>(); // @19
        int head = 0; // @20
        while (head < int(queue.size())) { // @21
            TreeNode* node = queue[head]; // @22
            head += 1; // @23
            if (node == nullptr) { // @24
                parts.push_back("#"s); // @25
            } else { // @26
                parts.push_back(to_string(node->val)); // @27
                queue.push_back(node->left); // @28
                queue.push_back(node->right); // @29
            }
        }
        return [&] { string text; for (int k = 0; k < int(parts.size()); ++k) { if (k) text += ","s; text += parts[k]; } return text; }(); // @32
    }

    TreeNode* deserialize(const string& encoded) { // @35
        vector<string> parts = [&] { vector<string> parts; size_t start = 0; for (size_t end = 0; end <= encoded.size(); ++end) if (end == encoded.size() || encoded[end] == ","s[0]) { parts.push_back(encoded.substr(start, end - start)); start = end + 1; } return parts; }(); // @36
        if (parts[0] == "#"s) { // @37
            return nullptr; // @38
        }
        TreeNode* root = makeTreeNode(stoi(parts[0])); // @40
        deque<TreeNode*> queue = deque<TreeNode*>(); // @41
        queue.push_back(root); // @42
        int pos = 1; // @43
        while (int(queue.size()) > 0) { // @44
            TreeNode* node = queue.front(); // @45
            queue.pop_front(); // @46
            if (parts[pos] != "#"s) { // @47
                node->left = makeTreeNode(stoi(parts[pos])); // @48
                queue.push_back(node->left); // @49
            }
            pos += 1; // @51
            if (parts[pos] != "#"s) { // @52
                node->right = makeTreeNode(stoi(parts[pos])); // @53
                queue.push_back(node->right); // @54
            }
            pos += 1; // @56
        }
        return root; // @58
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
