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
    TreeNode* sufficientSubset(TreeNode* root, int limit) { // @10
        if (!root) { // @11
            return nullptr; // @12
        }
        vector<TreeNode*> order; // @14
        vector<int> sums; // @15
        unordered_set<TreeNode*> keep; // @16
        order.push_back(root); // @17
        sums.push_back(root->val); // @18
        int i=0; // @19
        while (i<int(order.size())) { // @20
            TreeNode* node=order[i]; // @21
            int total=sums[i]; // @22
            if (!node->left && !node->right && total>=limit) { // @23
                keep.insert(node); // @24
            }
            if (node->left) { // @26
                order.push_back(node->left); // @27
                sums.push_back(total+node->left->val); // @28
            }
            if (node->right) { // @30
                order.push_back(node->right); // @31
                sums.push_back(total+node->right->val); // @32
            }
            i++; // @34
        }
        while (i>0) { // @36
            i--; // @37
            TreeNode* node=order[i]; // @38
            if (keep.count(node->left)) { // @39
                keep.insert(node); // @40
            } else { // @41
                node->left=nullptr; // @42
            }
            if (keep.count(node->right)) { // @44
                keep.insert(node); // @45
            } else { // @46
                node->right=nullptr; // @47
            }
        }
        return keep.count(root) ? root : nullptr; // @50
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
for (const auto& token : rootTokens) if (token != "null") in.range(in.integer(token), -100000, 100000);
int limit=in.range(in.num(),-1000000,1000000); auto result=s.sufficientSubset(root,limit);
vector<string> out;
vector<Solution::TreeNode*> nodes{result};
for(size_t i=0;i<nodes.size();i++) {
    auto v=nodes[i];
    out.push_back(v ? to_string(v->val) : "null");
    if(v) {
        nodes.push_back(v->left);
        nodes.push_back(v->right);
    }
}
while(!out.empty() && out.back()=="null") out.pop_back();
return out;
