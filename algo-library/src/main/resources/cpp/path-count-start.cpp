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
    int pathSum(TreeNode* root, int target) { // @10
        int result = pathSumRec(root, target); // @11
        return result; // @12
    }

    int pathSumRec(TreeNode* root, int target) { // @15
        if (root == nullptr) { // @16
            return 0; // @17
        }
        int result = count(root, static_cast<long long>(target)); // @19
        result += pathSumRec(root->left, target); // @20
        result += pathSumRec(root->right, target); // @21
        return result; // @22
    }

    int count(TreeNode* node, long long remain) { // @25
        if (node == nullptr) { // @26
            return 0; // @27
        }
        remain -= node->val; // @29
        int hits = remain == 0 ? 1 : 0; // @30
        hits += count(node->left, remain); // @31
        hits += count(node->right, remain); // @32
        return hits; // @33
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
auto target = in.num();
return s.pathSum(root, target);
