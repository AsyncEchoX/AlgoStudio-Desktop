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
    bool isSameTree(TreeNode* a, TreeNode* b) { // @10
        if (a == nullptr || b == nullptr) { // @11
            return a == b; // @12
        }
        deque<TreeNode*> first = deque<TreeNode*>(); // @14
        deque<TreeNode*> second = deque<TreeNode*>(); // @15
        first.push_back(a); // @16
        second.push_back(b); // @17
        while (int(first.size()) > 0) { // @18
            TreeNode* u = first.front(); // @19
            TreeNode* v = second.front(); // @20
            first.pop_front(); // @21
            second.pop_front(); // @22
            if (u->val != v->val) { // @23
                return false; // @24
            }
            for (int side = 0; side < 2; ++side) { // @26
                TreeNode* x = side == 0 ? u->left : u->right; // @27
                TreeNode* y = side == 0 ? v->left : v->right; // @28
                if (x == nullptr || y == nullptr) { // @29
                    if (x != y) { // @30
                        return false; // @31
                    }
                } else { // @33
                    first.push_back(x); // @34
                    second.push_back(y); // @35
                }
            }
        }
        return true; // @39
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
return s.isSameTree(a, b);
