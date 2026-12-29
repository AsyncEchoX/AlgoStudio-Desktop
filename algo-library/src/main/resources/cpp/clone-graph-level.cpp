class Solution {
public:
    struct Node { // @5
        int val; // @6
        vector<Node*> neighbors; // @7
        explicit Node(int val) : val(val) {} // @8
    };
    deque<Node> pool; // 由解法对象管理节点的生命周期，向末尾添加不会使已有指针失效。
    Node* makeNode(int val) { // 在节点池中构造节点。
        pool.emplace_back(val); // 就地保存新节点。
        return &pool.back(); // 返回新节点的稳定地址。
    }
    Node* cloneGraph(Node* node) { // @10
        if (node == nullptr) { // @11
            return nullptr; // @12
        }
        unordered_map<Node*, Node*> copies = unordered_map<Node*, Node*>(); // @14
        deque<Node*> queue = deque<Node*>(); // @15
        Node* root = makeNode(node->val); // @16
        copies[node] = root; // @17
        queue.push_back(node); // @18
        while (int(queue.size()) > 0) { // @19
            Node* cur = queue.front(); // @20
            queue.pop_front(); // @21
            Node* replica = copies[cur]; // @22
            for (Node* peer : cur->neighbors) { // @23
                if (!copies.contains(peer)) { // @24
                    copies[peer] = makeNode(peer->val); // @25
                    queue.push_back(peer); // @26
                }
                Node* linked = copies[peer]; // @28
                replica->neighbors.push_back(linked); // @29
            }
        }
        return root; // @32
    }
};
%%
int n=in.range(in.num(),0,12);
auto edgesIn=in.grid();
vector<Solution::Node*> originals;
for (int k=0;k<n;k++) originals.push_back(s.makeNode(k+1));
for (const auto& edgeIn:edgesIn) {
    in.check(edgeIn.size()==2,"每条边用两个编号表示。");
    auto aIn=originals.at(in.range(edgeIn[0],1,n)-1);
    auto bIn=originals.at(in.range(edgeIn[1],1,n)-1);
    in.check(aIn!=bIn && find(aIn->neighbors.begin(),aIn->neighbors.end(),bIn)==aIn->neighbors.end(),"输入应为简单无向图。");
    aIn->neighbors.push_back(bIn);
    bIn->neighbors.push_back(aIn);
}
Solution::Node* node=n==0?nullptr:originals.front();
auto cloneResult=s.cloneGraph(node);
map<int,Solution::Node*> reached;
queue<Solution::Node*> checkQ;
if (cloneResult) {checkQ.push(cloneResult); reached[cloneResult->val]=cloneResult;}
while (!checkQ.empty()) {
    auto cp=checkQ.front(); checkQ.pop();
    in.check(find(originals.begin(),originals.end(),cp)==originals.end(),"副本仍然指向原节点。");
    for (auto next:cp->neighbors) {
        if (!reached.count(next->val)) {reached[next->val]=next; checkQ.push(next);}
        else in.check(reached.at(next->val)==next,"同一节点被重复复制。");
    }
}
in.check(int(reached.size())==n,"请输入连通图。");
vector<vector<int>> out(n);
for (int i=1;i<=n;i++) {
    auto& peers=reached.at(i)->neighbors;
    in.check(peers.size()==originals[i-1]->neighbors.size(),"邻接大小不一致。");
    for (size_t j=0;j<peers.size();++j) {
        in.check(peers[j]->val==originals[i-1]->neighbors[j]->val,"邻接关系不一致。");
        out[i-1].push_back(peers[j]->val);
    }
}
return out;
