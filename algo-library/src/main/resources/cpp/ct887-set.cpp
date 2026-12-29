class Solution {
public:
    struct TreeNode { // @5
        int val; // @6
        TreeNode* left = nullptr, *right = nullptr, *parent = nullptr; // @7
        explicit TreeNode(int val) : val(val) {} // @8
    };
    deque<TreeNode> pool; // 由解法对象管理节点的生命周期，向末尾添加不会使已有指针失效。
    TreeNode* makeTreeNode(int val) { // 在节点池中构造节点。
        pool.emplace_back(val); // 就地保存新节点。
        return &pool.back(); // 返回新节点的稳定地址。
    }
    TreeNode* lowestCommonAncestor(TreeNode* p,TreeNode* q) { // @10
        unordered_set<TreeNode*> seen; // @11
        while (p) { // @12
            seen.insert(p); // @13
            p = p->parent; // @14
        }
        while (!seen.count(q)) { // @16
            q = q->parent; // @17
        }
        return q; // @19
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
        child->parent=v;
    }
}
unordered_set<int> used;
for(int k:keys){
    in.check(used.insert(k).second,"目标互不相同。");
    in.check(dict.count(k),"目标必须存在。");
    selected.push_back(dict.at(k));
}
auto result=s.lowestCommonAncestor(selected[0],selected[1]);
return result?to_string(result->val):string("null");
