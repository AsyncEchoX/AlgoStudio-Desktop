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
        TreeNode* level = root; // @11
        while (level != nullptr) { // @12
            TreeNode* head = nullptr; // @13
            TreeNode* tail = nullptr; // @14
            TreeNode* cur = level; // @15
            while (cur != nullptr) { // @16
                for (int side = 0; side < 2; ++side) { // @17
                    TreeNode* child = side == 0 ? cur->left : cur->right; // @18
                    if (child != nullptr) { // @19
                        if (head == nullptr) { // @20
                            head = child; // @21
                        } else { // @22
                            tail->next = child; // @23
                        }
                        tail = child; // @25
                    }
                }
                cur = cur->next; // @28
            }
            level = head; // @30
        }
        return root; // @32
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
