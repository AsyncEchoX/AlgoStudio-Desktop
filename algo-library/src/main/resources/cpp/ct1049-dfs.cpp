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
    bool isCousins(TreeNode* root,int x,int y) { // @10
        vector<int> depth(2); // @11
        vector<int> parent(2); // @12
        int count=visit(root,0,0,x,y,depth,parent); // @13
        return count==2 && depth[0]==depth[1] && parent[0]!=parent[1]; // @14
    }
    int visit(TreeNode* node,int d,int prev,int x,int y,vector<int>& depth,vector<int>& parent) { // @16
        if (!node) { // @17
            return 0; // @18
        }
        int count=0; // @20
        if (node->val==x || node->val==y) { // @21
            int i=node->val==x ? 0 : 1; // @22
            depth[i]=d; // @23
            parent[i]=prev; // @24
            count=1; // @25
        }
        count+=visit(node->left,d+1,node->val,x,y,depth,parent); // @27
        count+=visit(node->right,d+1,node->val,x,y,depth,parent); // @28
        return count; // @29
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
for (const auto& token : rootTokens) if (token != "null") in.range(in.integer(token), 1, 100);
set<int> vals;
for(const auto& token:rootTokens) if(token!="null") in.check(vals.insert(in.integer(token)).second,"节点值不能重复。");
int x=in.num();
int y=in.num();
in.check(x!=y && vals.count(x) && vals.count(y),"两个目标应不同且都存在。");
return s.isCousins(root,x,y);
