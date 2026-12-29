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
    double maximumAverageSubtree(TreeNode* root) { // @10
        vector<TreeNode*> roots = vector<TreeNode*>(); // @11
        roots.push_back(root); // @12
        int bestSum = 0; // @13
        int bestCount = 1; // @14
        while (int(roots.size()) > 0) { // @15
            TreeNode* start = roots.back(); // @16
            roots.pop_back(); // @17
            if (start->left != nullptr) { // @18
                roots.push_back(start->left); // @19
            }
            if (start->right != nullptr) { // @21
                roots.push_back(start->right); // @22
            }
            deque<TreeNode*> queue = deque<TreeNode*>(); // @24
            queue.push_back(start); // @25
            int total = 0; // @26
            int size = 0; // @27
            while (int(queue.size()) > 0) { // @28
                TreeNode* node = queue.front(); // @29
                queue.pop_front(); // @30
                total += node->val; // @31
                size += 1; // @32
                if (node->left != nullptr) { // @33
                    queue.push_back(node->left); // @34
                }
                if (node->right != nullptr) { // @36
                    queue.push_back(node->right); // @37
                }
            }
            if (static_cast<long long>(total) * bestCount > static_cast<long long>(bestSum) * size) { // @40
                bestSum = total; // @41
                bestCount = size; // @42
            }
        }
        return double(bestSum) / bestCount; // @45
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
in.check(root != nullptr, "树不能为空。"s);
vector<Solution::TreeNode*> todoIn = vector<Solution::TreeNode*>();
todoIn.push_back(root);
while (int(todoIn.size()) > 0) {
    Solution::TreeNode* curIn = todoIn.back();
    todoIn.pop_back();
    in.check(0 <= curIn->val && curIn->val <= 1000000, "节点值应在零至一百万之间。"s);
    if (curIn->left != nullptr) {
        todoIn.push_back(curIn->left);
    }
    if (curIn->right != nullptr) {
        todoIn.push_back(curIn->right);
    }
}
ostringstream outFmt; outFmt << fixed << setprecision(6) << s.maximumAverageSubtree(root); return outFmt.str();
