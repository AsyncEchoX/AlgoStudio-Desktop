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
    bool flipEquiv(TreeNode* a, TreeNode* b) { // @10
        bool result = visit(a, b); // @11
        return result; // @12
    }

    bool visit(TreeNode* a, TreeNode* b) { // @15
        if (!a || !b) { // @16
            return a == b; // @17
        }
        if (a->val != b->val) { // @19
            return false; // @20
        }
        int x = a->left ? a->left->val : -1; // @22
        int y = b->left ? b->left->val : -1; // @23
        bool swap = x != y; // @24
        bool ok = visit(a->left, swap ? b->right : b->left); // @25
        if (ok) { // @26
            ok = visit(a->right, swap ? b->left : b->right); // @27
        }
        return ok; // @29
    }
};
%%
auto aTokens = in.words();
in.check(aTokens.size() <= 63, "每棵树最多 63 个位置。");
Solution::TreeNode* a = aTokens.empty() || aTokens[0] == "null" ? nullptr : s.makeTreeNode(in.integer(aTokens[0]));
queue<Solution::TreeNode*> aQueue;
if (a) aQueue.push(a);
int aIndex = 1;
while (aIndex < int(aTokens.size()) && !aQueue.empty()) {
    auto aParent = aQueue.front();
    aQueue.pop();
    for (int aSide = 0; aSide < 2 && aIndex < int(aTokens.size()); ++aSide) {
        string aToken = aTokens[aIndex++];
        if (aToken == "null") continue;
        auto aChild = s.makeTreeNode(in.integer(aToken));
        if (aSide == 0) aParent->left = aChild;
        else aParent->right = aChild;
        aQueue.push(aChild);
    }
}
while (aIndex < int(aTokens.size())) in.check(aTokens[aIndex++] == "null", "树中有节点缺少父节点。");
auto bTokens = in.words();
in.check(bTokens.size() <= 63, "每棵树最多 63 个位置。");
Solution::TreeNode* b = bTokens.empty() || bTokens[0] == "null" ? nullptr : s.makeTreeNode(in.integer(bTokens[0]));
queue<Solution::TreeNode*> bQueue;
if (b) bQueue.push(b);
int bIndex = 1;
while (bIndex < int(bTokens.size()) && !bQueue.empty()) {
    auto bParent = bQueue.front();
    bQueue.pop();
    for (int bSide = 0; bSide < 2 && bIndex < int(bTokens.size()); ++bSide) {
        string bToken = bTokens[bIndex++];
        if (bToken == "null") continue;
        auto bChild = s.makeTreeNode(in.integer(bToken));
        if (bSide == 0) bParent->left = bChild;
        else bParent->right = bChild;
        bQueue.push(bChild);
    }
}
while (bIndex < int(bTokens.size())) in.check(bTokens[bIndex++] == "null", "树中有节点缺少父节点。");
set<int> aSeen;
for (const string& token : aTokens) if (token != "null") in.check(aSeen.insert(in.range(in.integer(token),0,99)).second, "树内值应互异。");
set<int> bSeen;
for (const string& token : bTokens) if (token != "null") in.check(bSeen.insert(in.range(in.integer(token),0,99)).second, "树内值应互异。");
return s.flipEquiv(a, b);
