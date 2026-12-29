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
    TreeNode* bstFromPreorder(const vector<int>& a) { // @10
        vector<int> pos(1); // @11
        auto tree = visit(a,pos,INT_MAX); // @12
        return tree; // @13
    }
    TreeNode* visit(const vector<int>& a,vector<int>& pos,int limit) { // @15
        int i = pos[0]; // @16
        if (i==int(a.size()) || a[i]>=limit) { // @17
            return nullptr; // @18
        }
        auto root = makeTreeNode(a[i]); // @20
        pos[0]++; // @21
        root->left = visit(a,pos,a[i]); // @22
        root->right = visit(a,pos,limit); // @23
        return root; // @24
    }
};
%%
auto a=in.ints();
in.check(a.size()<=32,"最多 32 项。");
set<int> seen;
for(int x:a) in.check(seen.insert(in.range(x,0,1000)).second,"数字不能重复。");
in.check(!a.empty(),"不能为空。");
int low=0;
vector<int> ancestors;
for(int x:a){
    in.check(x>low,"非法先序。");
    while(!ancestors.empty() && ancestors.back()<x){ low=ancestors.back(); ancestors.pop_back(); }
    ancestors.push_back(x);
}
vector<string> result;
queue<Solution::TreeNode*> level;
level.push(s.bstFromPreorder(a));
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
