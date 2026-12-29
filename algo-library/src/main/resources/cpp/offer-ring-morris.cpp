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
    TreeNode* treeToDoublyList(TreeNode* root) { // @10
        if (root == nullptr) { // @11
            return nullptr; // @12
        }
        TreeNode* cur = root; // @14
        TreeNode* prev = nullptr; // @15
        while (cur != nullptr) { // @16
            if (cur->left != nullptr) { // @17
                TreeNode* pred = cur->left; // @18
                while (pred->right != nullptr && pred->right != cur) { // @19
                    pred = pred->right; // @20
                }
                if (pred->right == nullptr) { // @22
                    pred->right = cur; // @23
                    cur = cur->left; // @24
                    continue; // @25
                }
                pred->right = nullptr; // @27
            }
            cur->left = prev; // @29
            prev = cur; // @30
            cur = cur->right; // @31
        }
        TreeNode* tail = prev; // @33
        while (prev->left != nullptr) { // @34
            prev->left->right = prev; // @35
            prev = prev->left; // @36
        }
        prev->left = tail; // @38
        tail->right = prev; // @39
        return prev; // @40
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
vector<Solution::TreeNode*> todo = vector<Solution::TreeNode*>();
Solution::TreeNode* scan = root;
vector<int> ordered = vector<int>();
while (scan != nullptr || int(todo.size()) > 0) {
    while (scan != nullptr) {
        todo.push_back(scan);
        scan = scan->left;
    }
    scan = todo.back();
    todo.pop_back();
    in.check(int(ordered.size()) == 0 || ordered.back() < scan->val, "请输入中序严格递增的二叉搜索树。"s);
    ordered.push_back(scan->val);
    scan = scan->right;
}
auto firstNode = s.treeToDoublyList(root);
auto nodeOut=firstNode;
vector<int> valuesOut;
if (firstNode) do {
    in.check(nodeOut->right && nodeOut->right->left==nodeOut && valuesOut.size()<ordered.size(),"双向连接不完整。");
    valuesOut.push_back(nodeOut->val);
    nodeOut=nodeOut->right;
} while (nodeOut!=firstNode);
in.check(ordered==valuesOut,"循环链表没有按中序覆盖全部节点。");
return valuesOut;
