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
    TreeNode* inorderSuccessor(TreeNode* root,TreeNode* p) { // @10
        vector<TreeNode*> st; // @11
        TreeNode* prev=nullptr; // @12
        while (root || !st.empty()) { // @13
            while (root) { // @14
                st.push_back(root); // @15
                root=root->left; // @16
            }
            root=st.back(); // @18
            st.pop_back(); // 移除已取出的栈顶。
            if (prev==p) { // @19
                return root; // @20
            }
            prev=root; // @22
            root=root->right; // @23
        }
        return nullptr; // @25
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
vector<Solution::TreeNode*> orig; vector<int> rootOrdered = vector<int>();
while (rootScan != nullptr || int(rootTodo.size()) > 0) {
    while (rootScan != nullptr) {
        rootTodo.push_back(rootScan);
        rootScan = rootScan->left;
    }
    rootScan = rootTodo.back();
    rootTodo.pop_back();
    in.check(int(rootOrdered.size()) == 0 || rootOrdered.back() < rootScan->val, "请输入中序严格递增的二叉搜索树。"s);
    rootOrdered.push_back(rootScan->val); orig.push_back(rootScan);
    rootScan = rootScan->right;
}
int target=in.num();
auto at=find(rootOrdered.begin(),rootOrdered.end(),target);
in.check(at!=rootOrdered.end(),"目标节点必须存在。");
auto result=s.inorderSuccessor(root,orig[at-rootOrdered.begin()]);
in.check(!result || find(orig.begin(),orig.end(),result)!=orig.end(),"返回值必须是树中的节点。");
return result?to_string(result->val):string("null");
