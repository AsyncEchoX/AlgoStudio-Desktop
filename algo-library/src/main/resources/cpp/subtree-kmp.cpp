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
    bool isSubtree(TreeNode* root, TreeNode* target) { // @10
        vector<string> text = vector<string>(); // @11
        vector<string> pattern = vector<string>(); // @12
        encode(root, text); // @13
        encode(target, pattern); // @14
        vector<int> prefix = vector<int>(int(pattern.size())); // @15
        int j = 0; // @16
        for (int i = 1; i < int(pattern.size()); ++i) { // @17
            while (j > 0 && pattern[j] != pattern[i]) { // @18
                j = prefix[j - 1]; // @19
            }
            if (pattern[i] == pattern[j]) { // @21
                j += 1; // @22
            }
            prefix[i] = j; // @24
        }
        j = 0; // @26
        for (const auto& token : text) { // @27
            while (j > 0 && token != pattern[j]) { // @28
                j = prefix[j - 1]; // @29
            }
            if (token == pattern[j]) { // @31
                j += 1; // @32
            }
            if (j == int(pattern.size())) { // @34
                return true; // @35
            }
        }
        return false; // @38
    }

    void encode(TreeNode* node, vector<string>& out) { // @41
        if (node == nullptr) { // @42
            out.push_back("#"s); // @43
            return; // @44
        }
        out.push_back(to_string(node->val)); // @46
        encode(node->left, out); // @47
        encode(node->right, out); // @48
        return; // @49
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
auto targetTokens = in.words();
in.check(targetTokens.size() <= 63, "每棵树最多 63 个位置。");
Solution::TreeNode* target = targetTokens.empty() || targetTokens[0] == "null" ? nullptr : s.makeTreeNode(in.integer(targetTokens[0]));
queue<Solution::TreeNode*> targetQueue;
if (target) targetQueue.push(target);
int targetIndex = 1;
while (targetIndex < int(targetTokens.size()) && !targetQueue.empty()) {
    auto targetParent = targetQueue.front();
    targetQueue.pop();
    for (int targetSide = 0; targetSide < 2 && targetIndex < int(targetTokens.size()); ++targetSide) {
        string targetToken = targetTokens[targetIndex++];
        if (targetToken == "null") continue;
        auto targetChild = s.makeTreeNode(in.integer(targetToken));
        if (targetSide == 0) targetParent->left = targetChild;
        else targetParent->right = targetChild;
        targetQueue.push(targetChild);
    }
}
while (targetIndex < int(targetTokens.size())) in.check(targetTokens[targetIndex++] == "null", "树中有节点缺少父节点。");
in.check(target != nullptr, "目标树不能为空。"s);
return s.isSubtree(root, target);
