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
        vector<TreeNode*> stack; // @11
        TreeNode* root = nullptr; // @12
        for (int x : a) { // @13
            TreeNode* node = makeTreeNode(x); // @14
            while (!stack.empty() && stack.back()->val < x) { // @15
                node->left = stack.back(); // @16
                stack.pop_back(); // 缩短路径。
            }
            if (stack.empty()) { // @18
                root = node; // @19
            } else { // @20
                stack.back()->right = node; // @21
            }
            stack.push_back(node); // @23
        }
        return root; // @25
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
