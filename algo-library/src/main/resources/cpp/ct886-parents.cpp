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
    TreeNode* lowestCommonAncestor(TreeNode* root,TreeNode* p,TreeNode* q) { // @10
        unordered_map<TreeNode*,TreeNode*> parent; // @11
        vector<TreeNode*> stack; // @12
        if (root) { // @13
            parent[root] = nullptr; // @14
            stack.push_back(root); // @15
        }
        while (!stack.empty()) { // @17
            auto node = stack.back(); stack.pop_back(); // @18
            if (node->right) { // @19
                parent[node->right] = node; // @20
                stack.push_back(node->right); // @21
            }
            if (node->left) { // @23
                parent[node->left] = node; // @24
                stack.push_back(node->left); // @25
            }
        }
        if (!parent.count(p) || !parent.count(q)) { // @28
            return nullptr; // @29
        }
        unordered_set<TreeNode*> seen; // @31
        while (p) { // @32
            seen.insert(p); // @33
            p = parent.at(p); // @34
        }
        while (!seen.count(q)) { // @36
            q = parent.at(q); // @37
        }
        return q; // @39
    }
};
%%
auto nodeTokens = in.words();
in.check(nodeTokens.size() <= 63, "每棵树最多 63 个位置。");
Solution::TreeNode* node = nodeTokens.empty() || nodeTokens[0] == "null" ? nullptr : s.makeTreeNode(in.integer(nodeTokens[0]));
queue<Solution::TreeNode*> nodeQueue;
if (node) nodeQueue.push(node);
int nodeIndex = 1;
while (nodeIndex < int(nodeTokens.size()) && !nodeQueue.empty()) {
    auto nodeParent = nodeQueue.front();
    nodeQueue.pop();
    for (int nodeSide = 0; nodeSide < 2 && nodeIndex < int(nodeTokens.size()); ++nodeSide) {
        string nodeToken = nodeTokens[nodeIndex++];
        if (nodeToken == "null") continue;
        auto nodeChild = s.makeTreeNode(in.integer(nodeToken));
        if (nodeSide == 0) nodeParent->left = nodeChild;
        else nodeParent->right = nodeChild;
        nodeQueue.push(nodeChild);
    }
}
while (nodeIndex < int(nodeTokens.size())) in.check(nodeTokens[nodeIndex++] == "null", "树中有节点缺少父节点。");
auto keys=in.ints();
in.check(keys.size()==2,"目标数量不合要求。");
unordered_map<int,Solution::TreeNode*> dict;
vector<Solution::TreeNode*> nodes,selected;
if(node) nodes.push_back(node);
for(size_t i=0;i<nodes.size();i++){
    auto v=nodes[i];
    in.check(!dict.count(v->val),"节点值须唯一。");
    dict[v->val]=v;
    for(auto child:{v->left,v->right}) if(child){
        nodes.push_back(child);

    }
}
unordered_set<int> used;
for(int k:keys){
    in.check(used.insert(k).second,"目标互不相同。");
    if(!dict.count(k)) dict[k]=s.makeTreeNode(k);
    selected.push_back(dict.at(k));
}
auto result=s.lowestCommonAncestor(node,selected[0],selected[1]);
return result?to_string(result->val):string("null");
