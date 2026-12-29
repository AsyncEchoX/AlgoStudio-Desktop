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
    TreeNode* sortedArrayToBST(vector<int>& nums) { // @10
        int n = int(nums.size()); // @11
        if (n == 0) { // @12
            return nullptr; // @13
        }
        TreeNode* root = makeTreeNode(nums[n / 2]); // @15
        deque<TreeNode*> queue = deque<TreeNode*>(); // @16
        deque<int> lo = deque<int>(); // @17
        deque<int> hi = deque<int>(); // @18
        queue.push_back(root); // @19
        lo.push_back(0); // @20
        hi.push_back(n); // @21
        while (int(queue.size()) > 0) { // @22
            TreeNode* node = queue.front(); // @23
            queue.pop_front(); // @24
            int left = lo.front(); // @25
            lo.pop_front(); // @26
            int right = hi.front(); // @27
            hi.pop_front(); // @28
            int mid = (left + right) / 2; // @29
            if (left < mid) { // @30
                node->left = makeTreeNode(nums[(left + mid) / 2]); // @31
                queue.push_back(node->left); // @32
                lo.push_back(left); // @33
                hi.push_back(mid); // @34
            }
            if (mid + 1 < right) { // @36
                node->right = makeTreeNode(nums[(mid + 1 + right) / 2]); // @37
                queue.push_back(node->right); // @38
                lo.push_back(mid + 1); // @39
                hi.push_back(right); // @40
            }
        }
        return root; // @43
    }
};
%%
auto nums = in.ints();
for (int z = 1; z < int(nums.size()); ++z) {
    in.check(nums[z - 1] < nums[z], "输入需要严格递增。"s);
}
in.check(int(nums.size()) <= 31, "最多 31 个数。"s);
vector<string> result;
queue<Solution::TreeNode*> level;
level.push(s.sortedArrayToBST(nums));
while (!level.empty()) {
    auto node = level.front();
    level.pop();
    if (!node) result.push_back("null");
    else {
        in.check(result.size() <= 512, "返回的结构不是树。");
        result.push_back(to_string(node->val));
        level.push(node->left);
        level.push(node->right);
    }
}
while (!result.empty() && result.back() == "null") result.pop_back();
return result;
