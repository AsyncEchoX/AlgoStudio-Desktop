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
    bool isCompleteTree(TreeNode* root) { // @10
        int size = count(root); // @11
        bool valid = checkIndex(root, 1, size); // @12
        return valid; // @13
    }

    int count(TreeNode* node) { // @16
        if (node == nullptr) { // @17
            return 0; // @18
        }
        int left = count(node->left); // @20
        int right = count(node->right); // @21
        return 1 + left + right; // @22
    }

    bool checkIndex(TreeNode* node, int pos, int size) { // @25
        if (node == nullptr) { // @26
            return true; // @27
        }
        if (pos > size) { // @29
            return false; // @30
        }
        bool ok = checkIndex(node->left, pos * 2, size); // @32
        if (!ok) { // @33
            return false; // @34
        }
        ok = checkIndex(node->right, pos * 2 + 1, size); // @36
        return ok; // @37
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
return s.isCompleteTree(root);
