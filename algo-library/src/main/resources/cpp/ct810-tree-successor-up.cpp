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
    TreeNode* inorderSuccessor(TreeNode* node) { // @10
        if (node->right != nullptr) { // @11
            TreeNode* cur = node->right; // @12
            while (cur->left != nullptr) { // @13
                cur = cur->left; // @14
            }
            return cur; // @16
        }
        TreeNode* cur = node; // @18
        TreeNode* parent = cur->parent; // @19
        while (parent != nullptr && parent->right == cur) { // @20
            cur = parent; // @21
            parent = cur->parent; // @22
        }
        return parent; // @24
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
stack<Solution::TreeNode*> pathIn;
auto probe=node;
long long last=LLONG_MIN;
while(probe || !pathIn.empty()){
    while(probe){pathIn.push(probe); probe=probe->left;}
    probe=pathIn.top();
    pathIn.pop();
    in.check(last<probe->val,"须为严格二叉搜索树。");
    last=probe->val;
    probe=probe->right;
}
int keyIn=in.num();
vector<Solution::TreeNode*> levelIn;
if(node)levelIn.push_back(node);
Solution::TreeNode* selectedIn=nullptr;
unordered_set<int> valuesIn;
for(size_t pIn=0;pIn<levelIn.size();++pIn) {
    auto currentIn=levelIn[pIn];
    in.check(valuesIn.insert(currentIn->val).second,"节点值不能重复。");
    if(currentIn->val==keyIn)selectedIn=currentIn;
    for(auto childIn:{currentIn->left,currentIn->right}){
        if(!childIn)continue;
        childIn->parent=currentIn;
        levelIn.push_back(childIn);
    }
}
in.check(selectedIn!=nullptr,"给出的节点不在树中。");
node=selectedIn;
auto resultOut=s.inorderSuccessor(node); return resultOut==nullptr ? "null"s : to_string(resultOut->val);
