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
    vector<TreeNode*> generateTrees(int n) { // @10
        vector<TreeNode*> trees; // @11
        trees.push_back(makeTreeNode(1)); // @12
        for (int k = 2; k <= n; k++) { // @13
            vector<TreeNode*> next; // @14
            for (auto old : trees) { // @15
                auto top = makeTreeNode(k); // @16
                top->left = old; // @17
                next.push_back(top); // @18
                vector<TreeNode*> path; // @19
                auto cur = old; // @20
                while (cur) { // @21
                    path.push_back(cur); // @22
                    auto branch = makeTreeNode(k); // @23
                    branch->left = cur->right; // @24
                    for (int i = int(path.size())-1; i >= 0; i--) { // @25
                        auto src = path[i]; // @26
                        auto copy = makeTreeNode(src->val); // @27
                        copy->left = src->left; // @28
                        copy->right = branch; // @29
                        branch = copy; // @30
                    }
                    next.push_back(branch); // @32
                    cur = cur->right; // @33
                }
            }
            trees = std::move(next); // @36
        }
        return trees; // @38
    }
};
%%
int n=in.range(in.num(),1,5);
vector<vector<int>> out;
for(auto root:s.generateTrees(n)){
    vector<int> path;
    vector<Solution::TreeNode*> stack{root};
    while(!stack.empty()){
        auto node=stack.back();
        stack.pop_back();
        in.check(node && int(path.size())<n,"返回树结构有误。");
        path.push_back(node->val);
        if(node->right) stack.push_back(node->right);
        if(node->left) stack.push_back(node->left);
    }
    out.push_back(path);
}
sort(out.begin(),out.end());
return out;
