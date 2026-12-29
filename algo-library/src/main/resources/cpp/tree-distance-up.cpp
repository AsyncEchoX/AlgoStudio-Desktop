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
    vector<int> distanceK(TreeNode* root, int target, int k) { // @10
        vector<int> ans = vector<int>(); // @11
        int depth = locate(root, target, k, ans); // @12
        return ans; // @13
    }

    int locate(TreeNode* node, int target, int k, vector<int>& ans) { // @16
        if (node == nullptr) { // @17
            return -1; // @18
        }
        if (node->val == target) { // @20
            collect(node, k, ans); // @21
            return 0; // @22
        }
        int distance = locate(node->left, target, k, ans); // @24
        TreeNode* other = node->right; // @25
        if (distance < 0) { // @26
            distance = locate(node->right, target, k, ans); // @27
            other = node->left; // @28
        }
        if (distance < 0) { // @30
            return -1; // @31
        }
        distance += 1; // @33
        if (distance == k) { // @34
            ans.push_back(node->val); // @35
        } else { // @36
            collect(other, k - distance - 1, ans); // @37
        }
        return distance; // @39
    }

    void collect(TreeNode* node, int remain, vector<int>& ans) { // @42
        if (node == nullptr || remain < 0) { // @43
            return; // @44
        }
        if (remain == 0) { // @46
            ans.push_back(node->val); // @47
            return; // @48
        }
        collect(node->left, remain - 1, ans); // @50
        collect(node->right, remain - 1, ans); // @51
        return; // @52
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
auto target = in.num();
auto k = in.num();
in.check(0 <= k && k <= 100, "k 取值为 0 至 100。"s);
in.check(root != nullptr, "目标节点所在的树不能为空。"s);
unordered_set<int> allValues = unordered_set<int>();
vector<Solution::TreeNode*> todo = vector<Solution::TreeNode*>();
todo.push_back(root);
while (int(todo.size()) > 0) {
    Solution::TreeNode* nodeIn = todo.back();
    todo.pop_back();
    in.check(!allValues.contains(nodeIn->val), "每个节点的值必须唯一。"s);
    allValues.insert(nodeIn->val);
    if (nodeIn->left != nullptr) {
        todo.push_back(nodeIn->left);
    }
    if (nodeIn->right != nullptr) {
        todo.push_back(nodeIn->right);
    }
}
in.check(allValues.contains(target), "目标节点必须在输入树中。"s);
auto values=s.distanceK(root, target, k);
sort(values.begin(),values.end());
return values;
