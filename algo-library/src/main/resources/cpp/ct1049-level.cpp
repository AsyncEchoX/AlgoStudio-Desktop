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
        if (root->val==x || root->val==y) { // @11
            return false; // @12
        }
        deque<TreeNode*> q; // @14
        q.push_back(root); // @15
        while (!q.empty()) { // @16
            int width=q.size(); // @17
            TreeNode* px=nullptr; // @18
            TreeNode* py=nullptr; // @19
            for (int i=0;i<width;i++) { // @20
                TreeNode* node=q.front(); // @21
                q.pop_front(); // 移除已读取的队首。
                array<TreeNode*,2> kids={node->left,node->right}; // @22
                for (TreeNode* child:kids) { // @23
                    if (child) { // @24
                        if (child->val==x) { // @25
                            px=node; // @26
                        }
                        if (child->val==y) { // @28
                            py=node; // @29
                        }
                        q.push_back(child); // @31
                    }
                }
            }
            if (px || py) { // @35
                return px && py && px!=py; // @36
            }
        }
        return false; // @39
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
