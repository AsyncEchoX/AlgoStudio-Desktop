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
    bool btreeGameWinningMove(TreeNode* root,int n,int x) { // @10
        vector<int> sides(2); // @11
        int total=visit(root,x,sides); // @12
        int outside=total-1-sides[0]-sides[1]; // @13
        int best=max(outside,max(sides[0],sides[1])); // @14
        return 2*best>n; // @15
    }
    int visit(TreeNode* node,int x,vector<int>& sides) { // @17
        if (!node) { // @18
            return 0; // @19
        }
        int left=visit(node->left,x,sides); // @21
        int right=visit(node->right,x,sides); // @22
        if (node->val==x) { // @23
            sides[0]=left; // @24
            sides[1]=right; // @25
        }
        return left+right+1; // @27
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
for (const auto& token : rootTokens) if (token != "null") in.range(in.integer(token), 1, 63);
set<int> vals;
int n=0;
for(const string& tok:rootTokens) if(tok!="null") { n++; vals.insert(in.integer(tok)); }
in.check(n%2==1 && int(vals.size())==n && *vals.rbegin()==n,"节点数须为奇数，编号为 1 至节点数且无重复。");
return s.btreeGameWinningMove(root,n,in.range(in.num(),1,n));
