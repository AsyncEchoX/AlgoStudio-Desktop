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
    bool twoSumBSTs(TreeNode* first,TreeNode* second,int target) { // @10
        vector<TreeNode*> up; // @11
        vector<TreeNode*> down; // @12
        while ((first || !up.empty()) && (second || !down.empty())) { // @13
            while (first) { // @14
                up.push_back(first); // @15
                first=first->left; // @16
            }
            while (second) { // @18
                down.push_back(second); // @19
                second=second->right; // @20
            }
            long long sum=1LL*up.back()->val+down.back()->val; // @22
            if (sum==target) { // @23
                return true; // @24
            }
            if (sum<target) { // @26
                first=up.back()->right; // @27
                up.pop_back(); // 丢弃已排除的最小项。
            } else { // @28
                second=down.back()->left; // @29
                down.pop_back(); // 丢弃已排除的最大项。
            }
        }
        return false; // @32
    }
};
%%
auto firstTokens = in.words();
in.check(firstTokens.size() <= 63, "每棵树最多 63 个位置。");
Solution::TreeNode* first = firstTokens.empty() || firstTokens[0] == "null" ? nullptr : s.makeTreeNode(in.integer(firstTokens[0]));
queue<Solution::TreeNode*> firstQueue;
if (first) firstQueue.push(first);
int firstIndex = 1;
while (firstIndex < int(firstTokens.size()) && !firstQueue.empty()) {
    auto firstParent = firstQueue.front();
    firstQueue.pop();
    for (int firstSide = 0; firstSide < 2 && firstIndex < int(firstTokens.size()); ++firstSide) {
        string firstToken = firstTokens[firstIndex++];
        if (firstToken == "null") continue;
        auto firstChild = s.makeTreeNode(in.integer(firstToken));
        if (firstSide == 0) firstParent->left = firstChild;
        else firstParent->right = firstChild;
        firstQueue.push(firstChild);
    }
}
while (firstIndex < int(firstTokens.size())) in.check(firstTokens[firstIndex++] == "null", "树中有节点缺少父节点。");
vector<Solution::TreeNode*> firstTodo = vector<Solution::TreeNode*>();
Solution::TreeNode* firstScan = first;
vector<int> firstOrdered = vector<int>();
while (firstScan != nullptr || int(firstTodo.size()) > 0) {
    while (firstScan != nullptr) {
        firstTodo.push_back(firstScan);
        firstScan = firstScan->left;
    }
    firstScan = firstTodo.back();
    firstTodo.pop_back();
    in.check(int(firstOrdered.size()) == 0 || firstOrdered.back() < firstScan->val, "请输入中序严格递增的二叉搜索树。"s);
    firstOrdered.push_back(firstScan->val);
    firstScan = firstScan->right;
}

auto secondTokens = in.words();
in.check(secondTokens.size() <= 63, "每棵树最多 63 个位置。");
Solution::TreeNode* second = secondTokens.empty() || secondTokens[0] == "null" ? nullptr : s.makeTreeNode(in.integer(secondTokens[0]));
queue<Solution::TreeNode*> secondQueue;
if (second) secondQueue.push(second);
int secondIndex = 1;
while (secondIndex < int(secondTokens.size()) && !secondQueue.empty()) {
    auto secondParent = secondQueue.front();
    secondQueue.pop();
    for (int secondSide = 0; secondSide < 2 && secondIndex < int(secondTokens.size()); ++secondSide) {
        string secondToken = secondTokens[secondIndex++];
        if (secondToken == "null") continue;
        auto secondChild = s.makeTreeNode(in.integer(secondToken));
        if (secondSide == 0) secondParent->left = secondChild;
        else secondParent->right = secondChild;
        secondQueue.push(secondChild);
    }
}
while (secondIndex < int(secondTokens.size())) in.check(secondTokens[secondIndex++] == "null", "树中有节点缺少父节点。");
vector<Solution::TreeNode*> secondTodo = vector<Solution::TreeNode*>();
Solution::TreeNode* secondScan = second;
vector<int> secondOrdered = vector<int>();
while (secondScan != nullptr || int(secondTodo.size()) > 0) {
    while (secondScan != nullptr) {
        secondTodo.push_back(secondScan);
        secondScan = secondScan->left;
    }
    secondScan = secondTodo.back();
    secondTodo.pop_back();
    in.check(int(secondOrdered.size()) == 0 || secondOrdered.back() < secondScan->val, "请输入中序严格递增的二叉搜索树。"s);
    secondOrdered.push_back(secondScan->val);
    secondScan = secondScan->right;
}
return s.twoSumBSTs(first,second,in.num());
