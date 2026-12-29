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
    TreeNode* constructMaximumBinaryTree(const vector<int>& a) { // @10
        int n = int(a.size()); // @11
        TreeNode* root = visit(a, 0, n); // @12
        return root; // @13
    }
    TreeNode* visit(const vector<int>& a, int l, int r) { // @15
        if (l == r) { // @16
            return nullptr; // @17
        }
        int m = l; // @19
        for (int i = l+1; i < r; i++) { // @20
            if (a[i] > a[m]) { // @21
                m = i; // @22
            }
        }
        TreeNode* node = makeTreeNode(a[m]); // @25
        node->left = visit(a,l,m); // @26
        node->right = visit(a,m+1,r); // @27
        return node; // @28
    }
};
%%
auto a=in.ints();
in.check(a.size()<=32,"最多 32 项。");
set<int> seen;
for(int x:a) in.check(seen.insert(in.range(x,0,1000)).second,"数字不能重复。");
vector<string> result;
queue<Solution::TreeNode*> level;
level.push(s.constructMaximumBinaryTree(a));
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
