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
    int longestConsecutive(TreeNode* root) { // @10
        if (!root) { // @11
            return 0; // @12
        }
        int best=1; // @14
        deque<TreeNode*> q; // @15
        q.push_back(root); // @16
        while (!q.empty()) { // @17
            TreeNode* node=q.front(); // @18
            q.pop_front(); // 删除已处理的容器位置。
            int down=arm(node,-1); // @19
            int up=arm(node,1); // @20
            best=max(best,down+up-1); // @21
            if (node->left) { // @22
                q.push_back(node->left); // @23
            }
            if (node->right) { // @25
                q.push_back(node->right); // @26
            }
        }
        return best; // @29
    }
    int arm(TreeNode* node,int step) { // @31
        int length=1; // @32
        if (node->left && node->left->val-node->val==step) { // @33
            int next=arm(node->left,step); // @34
            length=max(length,next+1); // @35
        }
        if (node->right && node->right->val-node->val==step) { // @37
            int next=arm(node->right,step); // @38
            length=max(length,next+1); // @39
        }
        return length; // @41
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
for (const auto& token : rootTokens) if (token != "null") in.range(in.integer(token), -30000, 30000);
return s.longestConsecutive(root);
