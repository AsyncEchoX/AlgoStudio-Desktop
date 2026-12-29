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
        auto state=visit(root); // @11
        return state[2]; // @12
    }
    array<int,3> visit(TreeNode* node) { // @14
        if (!node) { // @15
            return {0,0,0}; // @16
        }
        array<int,3> state={1,1,1}; // @18
        array<TreeNode*,2> kids={node->left,node->right}; // @19
        for (TreeNode* child:kids) { // @20
            if (child) { // @21
                auto part=visit(child); // @22
                state[2]=max(state[2],part[2]); // @23
                int delta=child->val-node->val; // @24
                if (delta==1 || delta==-1) { // @25
                    int k=delta==1?0:1; // @26
                    state[k]=max(state[k],1+part[k]); // @27
                }
            }
        }
        int span=state[0]+state[1]-1; // @31
        state[2]=max(state[2],span); // @32
        return state; // @33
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
