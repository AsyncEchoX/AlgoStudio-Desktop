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
    Node* cloneTree(Node* root) { // @10
        if (!root) { // @11
            return nullptr; // @12
        }
        Node* result = makeNode(root->val); // @14
        deque<Node*> src; // @15
        deque<Node*> dst; // @16
        src.push_back(root); // @17
        dst.push_back(result); // @18
        while (!src.empty()) { // @19
            Node* node = src.front(); // @20
            src.pop_front(); // 删除原队首。
            Node* copy = dst.front(); // @21
            dst.pop_front(); // 同步删除副本队首。
            for (Node* child : node->children) { // @22
                Node* fresh = makeNode(child->val); // @23
                copy->children.push_back(fresh); // @24
                src.push_back(child); // @25
                dst.push_back(fresh); // @26
            }
        }
        return result; // @29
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
auto rebuilt=s.cloneTree(root);
vector<Solution::Node*> queueOut;
vector<string> result;
if (rebuilt) {queueOut.push_back(rebuilt);result.push_back(to_string(rebuilt->val));}
for(size_t idx=0;idx<queueOut.size();idx++) {
    auto cp=queueOut[idx];
    in.check(idx<originals.size() && cp!=originals[idx] && cp->val==originals[idx]->val &&
           cp->children.size()==originals[idx]->children.size(),"副本节点有误。");
    result.push_back("null");
    for(auto child:cp->children) {result.push_back(to_string(child->val)); queueOut.push_back(child);}
}
in.check(originals.size()==queueOut.size(),"副本丢失节点。");
while (!result.empty() && result.back()=="null") result.pop_back();
return result;
