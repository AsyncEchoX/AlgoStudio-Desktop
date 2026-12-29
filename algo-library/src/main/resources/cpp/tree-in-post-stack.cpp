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
    TreeNode* buildTree(vector<int>& inorder, vector<int>& postorder) { // @10
        int n = int(inorder.size()); // @11
        if (n == 0) { // @12
            return nullptr; // @13
        }
        TreeNode* root = makeTreeNode(postorder[n - 1]); // @15
        vector<TreeNode*> stack = vector<TreeNode*>(); // @16
        stack.push_back(root); // @17
        int j = n - 1; // @18
        for (int i = n - 2; i > -1; --i) { // @19
            TreeNode* node = stack.back(); // @20
            TreeNode* child = makeTreeNode(postorder[i]); // @21
            if (node->val != inorder[j]) { // @22
                node->right = child; // @23
            } else { // @24
                while (int(stack.size()) > 0 && stack.back()->val == inorder[j]) { // @25
                    node = stack.back(); // @26
                    stack.pop_back(); // @27
                    j -= 1; // @28
                }
                node->left = child; // @30
            }
            stack.push_back(child); // @32
        }
        return root; // @34
    }
};
%%
auto inorder = in.ints();
auto postorder = in.ints();
in.check(0 <= int(inorder.size()) && int(inorder.size()) <= 30, "inorder 长度应在 0 到 30 之间。"s);
for (int item : inorder) {
    in.check(-1000000 <= item && item <= 1000000, "inorder 每个值应在 -1000000 至 1000000 之间。"s);
}
in.check(int(postorder.size()) == int(inorder.size()), "中序和后序的长度应相同。"s);
unordered_set<int> unique = unordered_set<int>();
for (int valueIn : inorder) {
    unique.insert(valueIn);
}
in.check(int(unique.size()) == int(inorder.size()), "节点值不能重复。"s);
vector<int> pending = vector<int>();
int posIn = int(inorder.size()) - 1;
for (int z = int(postorder.size()) - 1; z > -1; --z) {
    pending.push_back(postorder[z]);
    while (int(pending.size()) > 0 && posIn >= 0 && pending.back() == inorder[posIn]) {
        pending.pop_back();
        posIn -= 1;
    }
}
in.check(posIn < 0, "两组序列无法构成同一棵二叉树。"s);
vector<string> result;
queue<Solution::TreeNode*> level;
level.push(s.buildTree(inorder, postorder));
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
