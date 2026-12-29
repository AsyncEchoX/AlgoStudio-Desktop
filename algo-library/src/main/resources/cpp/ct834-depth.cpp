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
    vector<double> averageOfLevels(TreeNode* root) { // @10
        vector<double> out; // @11
        if (!root) { // @12
            return out; // @13
        }
        vector<long long> sums; // @15
        vector<int> counts; // @16
        int h = visit(root,0,sums,counts); // @17
        for (int i=0;i<h;i++) { // @18
            double mean = double(sums[i])/counts[i]; // @19
            out.push_back(mean); // @20
        }
        return out; // @22
    }
    int visit(TreeNode* node,int d,vector<long long>& sums,vector<int>& counts) { // @24
        if (!node) { // @25
            return 0; // @26
        }
        if (d==int(sums.size())) { // @28
            sums.push_back(0); // @29
            counts.push_back(0); // @30
        }
        sums[d] += node->val; // @32
        counts[d]++; // @33
        int left = visit(node->left,d+1,sums,counts); // @34
        int right = visit(node->right,d+1,sums,counts); // @35
        return max(left,right)+1; // @36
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
return s.averageOfLevels(root);
