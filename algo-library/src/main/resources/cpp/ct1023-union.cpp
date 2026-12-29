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
        vector<int> parent(n+1); // @11
        vector<int> size(n+1); // @12
        for (int i=1;i<=n;i++) { // @13
            parent[i]=i; // @14
            size[i]=1; // @15
        }
        int best=n>1 ? 1 : 0; // @17
        deque<TreeNode*> q; // @18
        q.push_back(root); // @19
        while (!q.empty()) { // @20
            TreeNode* node=q.front(); // @21
            q.pop_front(); // 删除已处理的容器位置。
            array<TreeNode*,2> children={node->left,node->right}; // @22
            for (TreeNode* child:children) { // @23
                if (child) { // @24
                    q.push_back(child); // @25
                    int a=node->val; // @26
                    int b=child->val; // @27
                    if (a!=x && b!=x) { // @28
                        while (parent[a]!=a) { // @29
                            a=parent[a]; // @30
                        }
                        while (parent[b]!=b) { // @32
                            b=parent[b]; // @33
                        }
                        if (size[a]<size[b]) { // @35
                            int temp=a; // @36
                            a=b; // @37
                            b=temp; // @38
                        }
                        parent[b]=a; // @40
                        size[a]+=size[b]; // @41
                        best=max(best,size[a]); // @42
                    }
                }
            }
        }
        return 2*best>n; // @47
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
