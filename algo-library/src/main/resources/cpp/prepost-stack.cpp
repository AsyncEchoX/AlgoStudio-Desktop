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
    TreeNode* constructFromPrePost(vector<int>& pre, vector<int>& post) { // @10
        if (int(pre.size()) == 0) { // @11
            return nullptr; // @12
        }
        TreeNode* root = makeTreeNode(pre[0]); // @14
        vector<TreeNode*> stack = vector<TreeNode*>(); // @15
        stack.push_back(root); // @16
        int pos = 0; // @17
        for (int i = 1; i < int(pre.size()); ++i) { // @18
            TreeNode* parent = stack.back(); // @19
            TreeNode* child = makeTreeNode(pre[i]); // @20
            if (parent->left == nullptr) { // @21
                parent->left = child; // @22
            } else { // @23
                parent->right = child; // @24
            }
            stack.push_back(child); // @26
            while (int(stack.size()) > 0 && stack.back()->val == post[pos]) { // @27
                stack.pop_back(); // @28
                pos += 1; // @29
            }
        }
        return root; // @32
    }
};
%%
auto pre = in.ints();
auto post = in.ints();
in.check(0 <= int(pre.size()) && int(pre.size()) <= 30, "pre 长度应在 0 到 30 之间。"s);
for (int item : pre) {
    in.check(-1000000 <= item && item <= 1000000, "pre 每个值应在 -1000000 至 1000000 之间。"s);
}
in.check(int(pre.size()) == int(post.size()), "两个遍历长度必须一样。"s);
unordered_set<int> unique = unordered_set<int>();
vector<int> counts = vector<int>(int(pre.size()));
vector<int> parents = vector<int>();
int indexIn = 0;
for (int iIn = 0; iIn < int(pre.size()); ++iIn) {
    in.check(!unique.contains(pre[iIn]), "节点值必须互异。"s);
    unique.insert(pre[iIn]);
    if (iIn > 0) {
        in.check(int(parents.size()) > 0, "只能有一棵树。"s);
        int parentIn = parents.back();
        counts[parentIn] += 1;
        in.check(counts[parentIn] <= 2, "二叉树节点最多有两个孩子。"s);
    }
    parents.push_back(iIn);
    while (int(parents.size()) > 0 && indexIn < int(post.size()) && post[indexIn] == pre[parents.back()]) {
        parents.pop_back();
        indexIn += 1;
    }
}
in.check(indexIn == int(post.size()), "无法同时匹配前序和后序。"s);
vector<string> result;
queue<Solution::TreeNode*> level;
level.push(s.constructFromPrePost(pre, post));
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
