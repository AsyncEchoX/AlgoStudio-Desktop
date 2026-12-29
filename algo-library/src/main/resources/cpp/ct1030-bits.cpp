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
    vector<bool> simulate(TreeNode* root,const vector<int>& targets) { // @10
        FindElements index(root); // @11
        vector<bool> out(targets.size()); // @12
        for (int i=0;i<int(targets.size());i++) { // @13
            out[i]=index.find(targets[i]); // @14
        }
        return out; // @16
    }
    struct FindElements { // @18
        TreeNode* origin; // @19
        FindElements(TreeNode* root) { // @20
            origin=root; // @21
            root->val=0; // @22
            deque<TreeNode*> q; // @23
            q.push_back(root); // @24
            while (!q.empty()) { // @25
                TreeNode* node=q.front(); // @26
                q.pop_front(); // 删除已处理的容器位置。
                if (node->left) { // @27
                    node->left->val=2*node->val+1; // @28
                    q.push_back(node->left); // @29
                }
                if (node->right) { // @31
                    node->right->val=2*node->val+2; // @32
                    q.push_back(node->right); // @33
                }
            }
        }
        bool find(int target) { // @37
            int code=target+1; // @38
            int bit=1; // @39
            while (bit<=code/2) { // @40
                bit*=2; // @41
            }
            bit/=2; // @43
            TreeNode* node=origin; // @44
            while (bit>0 && node) { // @45
                node=(code&bit)==0 ? node->left : node->right; // @46
                bit/=2; // @47
            }
            return node!=nullptr; // @49
        }
    };
};
%%
auto rootTokens = in.words();
in.check(rootTokens.size() <= 41, "每棵树最多 41 个位置。");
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
for (const auto& token : rootTokens) if (token != "null") in.range(in.integer(token), -1, -1);
in.check(root!=nullptr,"树不能为空。");
auto targets=in.ints();
in.check(targets.size()<=32,"至多 32 项查询。");
for(int x:targets) in.range(x,0,1000000);
return s.simulate(root,targets);
