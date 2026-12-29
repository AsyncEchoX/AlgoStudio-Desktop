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
    bool isSubStructure(TreeNode* root, TreeNode* pattern) { // @10
        if (root == nullptr || pattern == nullptr) { // @11
            return false; // @12
        }
        deque<TreeNode*> queue = deque<TreeNode*>(); // @14
        queue.push_back(root); // @15
        while (int(queue.size()) > 0) { // @16
            TreeNode* node = queue.front(); // @17
            queue.pop_front(); // @18
            if (node->val == pattern->val) { // @19
                bool ok = match(node, pattern); // @20
                if (ok) { // @21
                    return true; // @22
                }
            }
            if (node->left != nullptr) { // @25
                queue.push_back(node->left); // @26
            }
            if (node->right != nullptr) { // @28
                queue.push_back(node->right); // @29
            }
        }
        return false; // @32
    }

    bool match(TreeNode* node, TreeNode* pattern) { // @35
        if (pattern == nullptr) { // @36
            return true; // @37
        }
        if (node == nullptr || node->val != pattern->val) { // @39
            return false; // @40
        }
        bool leftOK = match(node->left, pattern->left); // @42
        if (!leftOK) { // @43
            return false; // @44
        }
        bool rightOK = match(node->right, pattern->right); // @46
        return rightOK; // @47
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
auto patternTokens = in.words();
in.check(patternTokens.size() <= 63, "每棵树最多 63 个位置。");
Solution::TreeNode* pattern = patternTokens.empty() || patternTokens[0] == "null" ? nullptr : s.makeTreeNode(in.integer(patternTokens[0]));
queue<Solution::TreeNode*> patternQueue;
if (pattern) patternQueue.push(pattern);
int patternIndex = 1;
while (patternIndex < int(patternTokens.size()) && !patternQueue.empty()) {
    auto patternParent = patternQueue.front();
    patternQueue.pop();
    for (int patternSide = 0; patternSide < 2 && patternIndex < int(patternTokens.size()); ++patternSide) {
        string patternToken = patternTokens[patternIndex++];
        if (patternToken == "null") continue;
        auto patternChild = s.makeTreeNode(in.integer(patternToken));
        if (patternSide == 0) patternParent->left = patternChild;
        else patternParent->right = patternChild;
        patternQueue.push(patternChild);
    }
}
while (patternIndex < int(patternTokens.size())) in.check(patternTokens[patternIndex++] == "null", "树中有节点缺少父节点。");
return s.isSubStructure(root, pattern);
