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
    struct TreeNode { // @10
        explicit TreeNode(int value):val(value) {} // @11
        int val; // @12
        TreeNode* left=nullptr; // @13
        TreeNode* right=nullptr; // @14
    };
    deque<TreeNode> binaryPool; // 由对象持有二叉节点，入队后原地址保持稳定。
    Node* roundTrip(Node* root) { // @16
        TreeNode* binary=encode(root); // @17
        Node* rebuilt=decode(binary); // @18
        return rebuilt; // @19
    }
    TreeNode* encode(Node* root) { // @21
        if (!root) { // @22
            return nullptr; // @23
        }
        TreeNode* binary=&binaryPool.emplace_back(root->val); // @25
        deque<Node*> nq; // @26
        deque<TreeNode*> bq; // @27
        nq.push_back(root); // @28
        bq.push_back(binary); // @29
        while (!nq.empty()) { // @30
            Node* parent=nq.front(); // @31
            nq.pop_front(); // 移除已取出的队首。
            TreeNode* peer=bq.front(); // @32
            bq.pop_front(); // 同步移除另一队首。
            TreeNode* prev=nullptr; // @33
            for (Node* child:parent->children) { // @34
                TreeNode* part=&binaryPool.emplace_back(child->val); // @35
                if (!prev) { // @36
                    peer->left=part; // @37
                } else { // @38
                    prev->right=part; // @39
                }
                prev=part; // @41
                nq.push_back(child); // @42
                bq.push_back(part); // @43
            }
        }
        return binary; // @46
    }
    Node* decode(TreeNode* binary) { // @48
        if (!binary) { // @49
            return nullptr; // @50
        }
        Node* root=makeNode(binary->val); // @52
        deque<Node*> nq; // @53
        deque<TreeNode*> bq; // @54
        nq.push_back(root); // @55
        bq.push_back(binary); // @56
        while (!nq.empty()) { // @57
            Node* parent=nq.front(); // @58
            nq.pop_front(); // 移除已取出的队首。
            TreeNode* peer=bq.front(); // @59
            bq.pop_front(); // 同步移除另一队首。
            TreeNode* cur=peer->left; // @60
            while (cur) { // @61
                Node* child=makeNode(cur->val); // @62
                parent->children.push_back(child); // @63
                nq.push_back(child); // @64
                bq.push_back(cur); // @65
                cur=cur->right; // @66
            }
        }
        return root; // @69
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
