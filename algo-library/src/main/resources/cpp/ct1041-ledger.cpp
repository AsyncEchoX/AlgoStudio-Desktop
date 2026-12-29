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
    int distributeCoins(TreeNode* root) { // @10
        if (!root) { // @11
            return 0; // @12
        }
        vector<TreeNode*> order; // @14
        vector<int> parent; // @15
        vector<int> net; // @16
        order.push_back(root); // @17
        parent.push_back(-1); // @18
        int i=0; // @19
        while (i<int(order.size())) { // @20
            TreeNode* node=order[i]; // @21
            net.push_back(node->val-1); // @22
            if (node->left) { // @23
                order.push_back(node->left); // @24
                parent.push_back(i); // @25
            }
            if (node->right) { // @27
                order.push_back(node->right); // @28
                parent.push_back(i); // @29
            }
            i++; // @31
        }
        int moves=0; // @33
        while (i>1) { // @34
            i--; // @35
            int p=parent[i]; // @36
            int delta=net[i]; // @37
            moves+=abs(delta); // @38
            net[p]+=delta; // @39
        }
        return moves; // @41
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
for (const auto& token : rootTokens) if (token != "null") in.range(in.integer(token), 0, 63);
int diff=0; for(const auto& a:rootTokens) if(a!="null") diff+=in.integer(a)-1; in.check(diff==0,"硬币总数应等于节点数。"); return s.distributeCoins(root);
