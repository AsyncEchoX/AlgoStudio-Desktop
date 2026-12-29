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
    Node* roundTrip(Node* root) { // @10
        string encoded = serialize(root); // @11
        Node* restored = deserialize(encoded); // @12
        return restored; // @13
    }

    string serialize(Node* root) { // @16
        if (root == nullptr) { // @17
            return ""s; // @18
        }
        vector<string> tokens = vector<string>(); // @20
        tokens.push_back(to_string(root->val)); // @21
        deque<Node*> queue = deque<Node*>(); // @22
        queue.push_back(root); // @23
        while (int(queue.size()) > 0) { // @24
            Node* node = queue.front(); // @25
            queue.pop_front(); // @26
            tokens.push_back(to_string(int(node->children.size()))); // @27
            for (Node* child : node->children) { // @28
                tokens.push_back(to_string(child->val)); // @29
                queue.push_back(child); // @30
            }
        }
        return [&] { string text; for (int k = 0; k < int(tokens.size()); ++k) { if (k) text += ","s; text += tokens[k]; } return text; }(); // @33
    }

    Node* deserialize(const string& encoded) { // @36
        if (int(encoded.size()) == 0) { // @37
            return nullptr; // @38
        }
        vector<string> tokens = [&] { vector<string> parts; size_t start = 0; for (size_t end = 0; end <= encoded.size(); ++end) if (end == encoded.size() || encoded[end] == ","s[0]) { parts.push_back(encoded.substr(start, end - start)); start = end + 1; } return parts; }(); // @40
        Node* root = makeNode(stoi(tokens[0])); // @41
        deque<Node*> queue = deque<Node*>(); // @42
        queue.push_back(root); // @43
        int pos = 1; // @44
        while (int(queue.size()) > 0) { // @45
            Node* node = queue.front(); // @46
            queue.pop_front(); // @47
            int count = stoi(tokens[pos]); // @48
            pos += 1; // @49
            for (int i = 0; i < count; ++i) { // @50
                Node* child = makeNode(stoi(tokens[pos])); // @51
                pos += 1; // @52
                node->children.push_back(child); // @53
                queue.push_back(child); // @54
            }
        }
        return root; // @57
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
auto rebuilt=s.roundTrip(root);
vector<Solution::Node*> queueOut;
vector<string> result;
if (rebuilt) {queueOut.push_back(rebuilt);result.push_back(to_string(rebuilt->val));}
for(size_t idx=0;idx<queueOut.size();idx++) {
    auto cp=queueOut[idx];
    in.check(idx<originals.size() && cp!=originals[idx] && cp->val==originals[idx]->val &&
           cp->children.size()==originals[idx]->children.size(),"序列化往返后节点有误。");
    result.push_back("null");
    for(auto child:cp->children) {result.push_back(to_string(child->val)); queueOut.push_back(child);}
}
in.check(originals.size()==queueOut.size(),"反序列化丢失节点。");
while (!result.empty() && result.back()=="null") result.pop_back();
return result;
