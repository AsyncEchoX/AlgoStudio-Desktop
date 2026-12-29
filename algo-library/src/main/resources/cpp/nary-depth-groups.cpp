class Solution {
public:
    struct Node { // @5
        int val; // @6
        vector<Node*> children; // @7
        explicit Node(int val) : val(val) {} // @8
    };
    deque<Node> pool; // 由解法对象管理节点的生命周期，向末尾添加不会使已有指针失效。
    Node* makeNode(int val) { // 在节点池中构造节点。
        pool.emplace_back(val); // 就地保存新节点。
        return &pool.back(); // 返回新节点的稳定地址。
    }
    vector<vector<int>> levelOrder(Node* root) { // @10
        vector<vector<int>> result = vector<vector<int>>(); // @11
        collect(root, 0, result); // @12
        return result; // @13
    }

    void collect(Node* node, int depth, vector<vector<int>>& result) { // @16
        if (node == nullptr) { // @17
            return; // @18
        }
        if (int(result.size()) == depth) { // @20
            result.push_back(vector<int>()); // @21
        }
        result[depth].push_back(node->val); // @23
        for (Node* child : node->children) { // @24
            collect(child, depth + 1, result); // @25
        }
        return; // @27
    }
};
%%
auto tokens=in.words();
in.check(tokens.size()<=48,"层序输入至多 48 项。");
vector<Solution::Node*> originals;
Solution::Node* root=tokens.empty()?nullptr:s.makeNode(in.integer(tokens[0]));
if (root) originals.push_back(root);
size_t p=1;
for(size_t parent=0;p<tokens.size();parent++) {
    in.check(parent<originals.size() && tokens[p++]=="null","每组孩子前应有 null 和对应的父节点。");
    while (p<tokens.size() && tokens[p]!="null") {
        auto child=s.makeNode(in.integer(tokens[p++]));
        originals[parent]->children.push_back(child);
        originals.push_back(child);
    }
}
return s.levelOrder(root);
