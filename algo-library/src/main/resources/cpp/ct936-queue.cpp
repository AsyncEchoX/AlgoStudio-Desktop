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
    vector<vector<string>> printTree(TreeNode* root) { // @10
        int h = 0; // @11
        deque<TreeNode*> q; // @12
        if (root) { // @13
            q.push_back(root); // @14
        }
        while (!q.empty()) { // @16
            h++; // @17
            for (int k=q.size();k>0;k--) { // @18
                auto v = q.front(); q.pop_front(); // @19
                if (v->left) { // @20
                    q.push_back(v->left); // @21
                }
                if (v->right) { // @23
                    q.push_back(v->right); // @24
                }
            }
        }
        int w = (1<<h)-1; // @28
        vector<vector<string>> grid; // @29
        for (int r=0;r<h;r++) { // @30
            grid.emplace_back(w,""); // @31
        }
        deque<int> cols; // @33
        if (root) { // @34
            q.push_back(root); // @35
            cols.push_back(w/2); // @36
        }
        int step = (w+1)/2; // @38
        for (int r=0;r<h;r++) { // @39
            step /= 2; // @40
            for (int k=q.size();k>0;k--) { // @41
                auto v = q.front(); q.pop_front(); // @42
                int c = cols.front(); cols.pop_front(); // @43
                grid[r][c] = to_string(v->val); // @44
                if (v->left) { // @45
                    q.push_back(v->left); // @46
                    cols.push_back(c-step); // @47
                }
                if (v->right) { // @49
                    q.push_back(v->right); // @50
                    cols.push_back(c+step); // @51
                }
            }
        }
        vector<vector<string>> out; // @55
        for (const auto& row:grid) { // @56
            out.push_back(row); // @57
        }
        return out; // @59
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
for (const auto& token : rootTokens) if (token != "null") in.range(in.integer(token), -99, 99);
queue<Solution::TreeNode*> todo;
if(root) todo.push(root);
int depth=0;
while(!todo.empty()){
    in.check(++depth<=5,"课堂树高至多五层。");
    for(int k=todo.size();k>0;k--){
        auto v=todo.front(); todo.pop();
        if(v->left) todo.push(v->left);
        if(v->right) todo.push(v->right);
    }
}
auto result=s.printTree(root);
for(auto& row:result) for(auto& x:row) if(x.empty())x="_";
return result;
