class Solution {
public:
    struct TreeNode { // @5
        int val; // @6
        TreeNode* left = nullptr, *right = nullptr, *next = nullptr; // @7
        explicit TreeNode(int val) : val(val) {} // @8
    };
    deque<TreeNode> pool; // 由解法对象管理节点的生命周期，向末尾添加不会使已有指针失效。
    TreeNode* makeTreeNode(int val) { // 在节点池中构造节点。
        pool.emplace_back(val); // 就地保存新节点。
        return &pool.back(); // 返回新节点的稳定地址。
    }
    TreeNode* connect(TreeNode* root) { // @10
        deque<TreeNode*> queue = deque<TreeNode*>(); // @11
        if (root != nullptr) { // @12
            queue.push_back(root); // @13
        }
        while (int(queue.size()) > 0) { // @15
            int size = int(queue.size()); // @16
            TreeNode* prev = nullptr; // @17
            for (int i = 0; i < size; ++i) { // @18
                TreeNode* cur = queue.front(); // @19
                queue.pop_front(); // @20
                if (prev != nullptr) { // @21
                    prev->next = cur; // @22
                }
                prev = cur; // @24
                if (cur->left != nullptr) { // @25
                    queue.push_back(cur->left); // @26
                    queue.push_back(cur->right); // @27
                }
            }
        }
        return root; // @31
    }
};
%%
auto rootTokens = in.words();
in.check((rootTokens.size() & (rootTokens.size()+1)) == 0 && find(rootTokens.begin(), rootTokens.end(), "null") == rootTokens.end(), "请输入完美二叉树的完整层序。");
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
auto treeResult=s.connect(root);
vector<string> result;
queue<Solution::TreeNode*> pendingNodes;
if (treeResult) pendingNodes.push(treeResult);
while (!pendingNodes.empty()) {
    int count=int(pendingNodes.size());
    for (int j=0;j<count;j++) {
        auto u=pendingNodes.front(); pendingNodes.pop();
        in.check(u->next==(j+1==count?nullptr:pendingNodes.front()),"同层指针指向有误。");
        result.push_back(to_string(u->val));
        if (u->left) pendingNodes.push(u->left);
        if (u->right) pendingNodes.push(u->right);
    }
    result.push_back("#");
}
return result;
