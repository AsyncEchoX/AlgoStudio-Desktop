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
    int rangeSumBST(TreeNode* root,int low,int high) { // @10
        vector<TreeNode*> st; // @11
        TreeNode* node=root; // @12
        int sum=0; // @13
        while (node || !st.empty()) { // @14
            while (node) { // @15
                if (node->val<low) { // @16
                    node=node->right; // @17
                } else { // @18
                    st.push_back(node); // @19
                    node=node->left; // @20
                }
            }
            if (st.empty()) { // @23
                break; // @24
            }
            node=st.back(); // @26
            st.pop_back(); // 从栈中移除已读节点。
            if (node->val>high) { // @27
                break; // @28
            }
            sum+=node->val; // @30
            node=node->right; // @31
        }
        return sum; // @33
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
vector<Solution::TreeNode*> rootTodo = vector<Solution::TreeNode*>();
Solution::TreeNode* rootScan = root;
vector<int> rootOrdered = vector<int>();
while (rootScan != nullptr || int(rootTodo.size()) > 0) {
    while (rootScan != nullptr) {
        rootTodo.push_back(rootScan);
        rootScan = rootScan->left;
    }
    rootScan = rootTodo.back();
    rootTodo.pop_back();
    in.check(int(rootOrdered.size()) == 0 || rootOrdered.back() < rootScan->val, "请输入中序严格递增的二叉搜索树。"s);
    rootOrdered.push_back(rootScan->val);
    rootScan = rootScan->right;
}
for(int x:rootOrdered) in.range(x,1,100000); int low=in.range(in.num(),1,100000); return s.rangeSumBST(root,low,in.range(in.num(),low,100000));
