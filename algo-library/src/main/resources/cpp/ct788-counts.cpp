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
    vector<int> findMode(TreeNode* root) { // @10
        vector<int> out; // @11
        int best = 0; // @12
        vector<TreeNode*> stack; // @13
        unordered_map<int,int> count; // @14
        if (root) { // @15
            stack.push_back(root); // @16
        }
        while (!stack.empty()) { // @18
            auto node=stack.back(); // @19
            stack.pop_back(); // 移除栈顶。
            int x=node->val; // @20
            int f=count[x]+1; // @21
            count[x]=f; // @22
            best=max(best,f); // @23
            if (node->right) { // @24
                stack.push_back(node->right); // @25
            }
            if (node->left) { // @27
                stack.push_back(node->left); // @28
            }
        }
        for (const auto& [x,num]:count) { // @31
            if (num==best) { // @32
                out.push_back(x); // @33
            }
        }
        sort(out.begin(),out.end()); // @36
        return out; // @37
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
stack<Solution::TreeNode*> path;
auto cur = root;
int prev = -10000;
while (cur || !path.empty()) {
    while (cur) {
        path.push(cur);
        cur = cur->left;
    }
    cur = path.top();
    path.pop();
    in.check(prev <= cur->val && cur->val <= 10000, "要求键在 -10000 至 10000 之间且中序非递减。");
    prev = cur->val;
    cur = cur->right;
}
return s.findMode(root);
