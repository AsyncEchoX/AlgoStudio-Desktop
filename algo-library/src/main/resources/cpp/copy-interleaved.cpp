class Solution {
public:
    struct Node { // @5
        int val; // @6
        Node* next = nullptr, *random = nullptr; // @7
        explicit Node(int val) : val(val) {} // @8
    };
    deque<Node> pool; // 由解法对象管理节点的生命周期，向末尾添加不会使已有指针失效。
    Node* makeNode(int val) { // 在节点池中构造节点。
        pool.emplace_back(val); // 就地保存新节点。
        return &pool.back(); // 返回新节点的稳定地址。
    }
    Node* copyRandomList(Node* head) { // @10
        if (head == nullptr) { // @11
            return nullptr; // @12
        }
        Node* cur = head; // @14
        while (cur != nullptr) { // @15
            Node* twin = makeNode(cur->val); // @16
            twin->next = cur->next; // @17
            cur->next = twin; // @18
            cur = twin->next; // @19
        }
        cur = head; // @21
        while (cur != nullptr) { // @22
            if (cur->random != nullptr) { // @23
                cur->next->random = cur->random->next; // @24
            }
            cur = cur->next->next; // @26
        }
        Node* result = head->next; // @28
        cur = head; // @29
        while (cur != nullptr) { // @30
            Node* twin = cur->next; // @31
            cur->next = twin->next; // @32
            if (cur->next != nullptr) { // @33
                twin->next = cur->next->next; // @34
            }
            cur = cur->next; // @36
        }
        return result; // @38
    }
};
%%
auto vals = in.ints();
auto targets = in.ints();
in.check(vals.size() <= 24 && vals.size() == targets.size(), "节点和随机指针数量应相同且不超过 24 个。");
vector<Solution::Node*> nodes;
for (int value : vals) nodes.push_back(s.makeNode(value));
for (int k = 0; k < int(vals.size()); ++k) {
    if (k + 1 < int(vals.size())) nodes[k]->next = nodes[k + 1];
    int dest = in.range(targets[k], -1, int(vals.size()) - 1);
    if (dest >= 0) nodes[k]->random = nodes[dest];
}
auto head = nodes.empty() ? nullptr : nodes[0];
auto clone = s.copyRandomList(head);
unordered_map<Solution::Node*, int> pos;
for (auto p = clone; p; p = p->next) pos[p] = int(pos.size());
vector<vector<int>> answer;
for (auto p = clone; p; p = p->next) answer.push_back({p->val, p->random ? pos.at(p->random) : -1});
return answer;
