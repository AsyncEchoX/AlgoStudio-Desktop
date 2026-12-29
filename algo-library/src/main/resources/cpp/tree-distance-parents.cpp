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
        unordered_map<TreeNode*, TreeNode*> parent = unordered_map<TreeNode*, TreeNode*>(); // @11
        parent[root] = nullptr; // @12
        vector<TreeNode*> stack = vector<TreeNode*>(); // @13
        stack.push_back(root); // @14
        TreeNode* start = root; // @15
        while (int(stack.size()) > 0) { // @16
            TreeNode* node = stack.back(); // @17
            stack.pop_back(); // @18
            if (node->val == target) { // @19
                start = node; // @20
            }
            for (int side = 0; side < 2; ++side) { // @22
                TreeNode* child = side == 0 ? node->left : node->right; // @23
                if (child != nullptr) { // @24
                    parent[child] = node; // @25
                    stack.push_back(child); // @26
                }
            }
        }
        deque<TreeNode*> queue = deque<TreeNode*>(); // @30
        unordered_set<TreeNode*> seen = unordered_set<TreeNode*>(); // @31
        queue.push_back(start); // @32
        seen.insert(start); // @33
        for (int depth = 0; depth < k; ++depth) { // @34
            int size = int(queue.size()); // @35
            if (size == 0) { // @36
                break; // @37
            }
            for (int i = 0; i < size; ++i) { // @39
                TreeNode* node = queue.front(); // @40
                queue.pop_front(); // @41
                for (int side = 0; side < 3; ++side) { // @42
                    TreeNode* nxt = side == 0 ? node->left : side == 1 ? node->right : parent[node]; // @43
                    if (nxt != nullptr && !seen.contains(nxt)) { // @44
                        seen.insert(nxt); // @45
                        queue.push_back(nxt); // @46
                    }
                }
            }
        }
        vector<int> ans = vector<int>(); // @51
        while (int(queue.size()) > 0) { // @52
            ans.push_back(queue.front()->val); // @53
            queue.pop_front(); // @54
        }
        return ans; // @56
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
