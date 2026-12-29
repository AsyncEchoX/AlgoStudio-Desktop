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
    vector<TreeNode*> findDuplicateSubtrees(TreeNode* root) { // @10
        unordered_map<string, int> ids = unordered_map<string, int>(); // @11
        unordered_map<int, int> freq = unordered_map<int, int>(); // @12
        vector<TreeNode*> result = vector<TreeNode*>(); // @13
        int rootId = identify(root, ids, freq, result); // @14
        return result; // @15
    }

    int identify(TreeNode* node, unordered_map<string, int>& ids, unordered_map<int, int>& freq, vector<TreeNode*>& result) { // @18
        if (node == nullptr) { // @19
            return 0; // @20
        }
        int left = identify(node->left, ids, freq, result); // @22
        int right = identify(node->right, ids, freq, result); // @23
        string key = to_string(node->val) + ","s + to_string(left) + ","s + to_string(right); // @24
        if (!ids.contains(key)) { // @25
            ids[key] = int(ids.size()) + 1; // @26
        }
        int code = ids[key]; // @28
        freq[code] = (freq.contains(code) ? freq.at(code) : 0) + 1; // @29
        if (freq[code] == 2) { // @30
            result.push_back(node); // @31
        }
        return code; // @33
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
auto nodesOut=s.findDuplicateSubtrees(root);
vector<vector<string>> valuesOut;
for(auto startOut:nodesOut){
    vector<Solution::TreeNode*> nextOut{startOut};
    vector<string> partOut;
    for(size_t zOut=0;zOut<nextOut.size();++zOut) {
        auto curOut=nextOut[zOut];
        if(!curOut){partOut.push_back("null"); continue;}
        partOut.push_back(to_string(curOut->val));
        nextOut.push_back(curOut->left);
        nextOut.push_back(curOut->right);
    }
    while(!partOut.empty() && partOut.back()=="null")partOut.pop_back();
    valuesOut.push_back(partOut);
}
return valuesOut;
