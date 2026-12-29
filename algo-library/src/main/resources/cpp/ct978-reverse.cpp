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
    vector<int> postorder(Node* root) { // @10
        vector<int> out; // @11
        vector<Node*> stack; // @12
        if (root) { // @13
            stack.push_back(root); // @14
        }
        while (!stack.empty()) { // @16
            auto node = stack.back(); stack.pop_back(); // @17
            out.push_back(node->val); // @18
            for (auto child:node->children) { // @19
                stack.push_back(child); // @20
            }
        }
        reverse(out.begin(),out.end()); // @23
        return out; // @24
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
return s.postorder(root);
