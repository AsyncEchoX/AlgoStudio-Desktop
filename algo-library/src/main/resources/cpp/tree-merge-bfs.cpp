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
    TreeNode* mergeTrees(TreeNode* a, TreeNode* b) { // @10
        if (a == nullptr) { // @11
            return b; // @12
        }
        if (b == nullptr) { // @14
            return a; // @15
        }
        deque<TreeNode*> first = deque<TreeNode*>(); // @17
        deque<TreeNode*> second = deque<TreeNode*>(); // @18
        first.push_back(a); // @19
        second.push_back(b); // @20
        while (int(first.size()) > 0) { // @21
            TreeNode* x = first.front(); // @22
            TreeNode* y = second.front(); // @23
            first.pop_front(); // @24
            second.pop_front(); // @25
            x->val += y->val; // @26
            if (x->left == nullptr) { // @27
                x->left = y->left; // @28
            } else { // @29
                if (y->left != nullptr) { // @30
                    first.push_back(x->left); // @31
                    second.push_back(y->left); // @32
                }
            }
            if (x->right == nullptr) { // @35
                x->right = y->right; // @36
            } else { // @37
                if (y->right != nullptr) { // @38
                    first.push_back(x->right); // @39
                    second.push_back(y->right); // @40
                }
            }
        }
        return a; // @44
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
vector<Solution::TreeNode*> allNodes = vector<Solution::TreeNode*>();
if (a != nullptr) {
    allNodes.push_back(a);
}
if (b != nullptr) {
    allNodes.push_back(b);
}
while (int(allNodes.size()) > 0) {
    Solution::TreeNode* nodeIn = allNodes.back();
    allNodes.pop_back();
    in.check(-1000000 <= nodeIn->val && nodeIn->val <= 1000000, "节点值的绝对值不超过一百万。"s);
    if (nodeIn->left != nullptr) {
        allNodes.push_back(nodeIn->left);
    }
    if (nodeIn->right != nullptr) {
        allNodes.push_back(nodeIn->right);
    }
}
vector<string> result;
queue<Solution::TreeNode*> level;
level.push(s.mergeTrees(a, b));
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
