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
    vector<TreeNode*> delNodes(TreeNode* root,const vector<int>& remove) { // @10
        unordered_set<int> cut; // @11
        for (int x:remove) { // @12
            cut.insert(x); // @13
        }
        vector<TreeNode*> out; // @15
        deque<TreeNode*> q; // @16
        if (root) { // @17
            q.push_back(root); // @18
            if (!cut.count(root->val)) { // @19
                out.push_back(root); // @20
            }
        }
        while (!q.empty()) { // @23
            auto node=q.front(); // @24
            q.pop_front(); // 移除已取的队首。
            bool gone=cut.count(node->val); // @25
            if (node->left) { // @26
                q.push_back(node->left); // @27
                if (cut.count(node->left->val)) { // @28
                    node->left=nullptr; // @29
                } else if (gone) { // @30
                    out.push_back(node->left); // @31
                }
            }
            if (node->right) { // @34
                q.push_back(node->right); // @35
                if (cut.count(node->right->val)) { // @36
                    node->right=nullptr; // @37
                } else if (gone) { // @38
                    out.push_back(node->right); // @39
                }
            }
        }
        return out; // @43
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
set<int> seen;
for(auto& v:rootTokens) if(v!="null") in.check(seen.insert(in.range(in.integer(v),1,1000)).second,"树节点值需互异。");
auto remove=in.ints();
in.check(remove.size()<=40,"删除项最多 40 个。");
seen.clear();
for(int x:remove) in.check(seen.insert(in.range(x,1,1000)).second,"删除值需互异。");
auto roots=s.delNodes(root,remove);
sort(roots.begin(),roots.end(),[](auto a,auto b){return a->val<b->val;});
vector<vector<string>> forest;
for(auto item:roots){
    vector<string> result;
    queue<Solution::TreeNode*> level;
    level.push(item);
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
    forest.push_back(result);
}
return forest;
