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
        int l = 1; // @11
        auto trees = visit(l,n); // @12
        return trees; // @13
    }
    vector<TreeNode*> visit(int l,int r) { // @15
        vector<TreeNode*> out; // @16
        if (l > r) { // @17
            out.push_back(nullptr); // @18
            return out; // @19
        }
        for (int key = l; key <= r; key++) { // @21
            auto left = visit(l,key-1); // @22
            auto right = visit(key+1,r); // @23
            for (auto a : left) { // @24
                for (auto b : right) { // @25
                    auto root = makeTreeNode(key); // @26
                    root->left = a; // @27
                    root->right = b; // @28
                    out.push_back(root); // @29
                }
            }
        }
        return out; // @33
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
