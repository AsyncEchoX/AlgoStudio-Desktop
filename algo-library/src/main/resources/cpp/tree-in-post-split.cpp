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
        unordered_map<int, int> indexMap = unordered_map<int, int>(); // @11
        for (int i = 0; i < int(inorder.size()); ++i) { // @12
            indexMap[inorder[i]] = i; // @13
        }
        TreeNode* root = build(postorder, indexMap, 0, int(inorder.size()), int(postorder.size()) - 1); // @15
        return root; // @16
    }

    TreeNode* build(vector<int>& postorder, unordered_map<int, int>& indexMap, int low, int high, int end) { // @19
        if (low >= high) { // @20
            return nullptr; // @21
        }
        TreeNode* root = makeTreeNode(postorder[end]); // @23
        int mid = indexMap[root->val]; // @24
        int size = high - mid - 1; // @25
        root->left = build(postorder, indexMap, low, mid, end - size - 1); // @26
        root->right = build(postorder, indexMap, mid + 1, high, end - 1); // @27
        return root; // @28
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
