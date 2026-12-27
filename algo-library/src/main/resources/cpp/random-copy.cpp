struct Node { // @18 重复值也有各自的节点地址
    int val; // @19
    Node *next = nullptr, *random = nullptr; // @20 两条指针独立，缺失时均为空
    explicit Node(int x) : val(x) {} // @21 初始化节点值，next 与 random 沿用成员初值 nullptr
};

class Solution {
    deque<Node> nodes; // 原链与副本使用不同的容器元素，尾部插入不影响已有地址
public:
    Node* copyRandomList(Node* head) { // @5 深拷贝包含任意随机指针的链表
        unordered_map<Node*, Node*> copies{{nullptr, nullptr}}; // @6 使用原节点地址作为键，空指针也有对应项
        for (Node* p = head; p; p = p->next) { // @7
            copies.emplace(p, &nodes.emplace_back(p->val)); // @8 先给每个原节点分配独立副本
        }
        for (Node* p = head; p; p = p->next) { // @10
            Node* q = copies.at(p); // @11
            q->next = copies.at(p->next); // @12
            q->random = copies.at(p->random); // @13 通过旧目标的地址查出对应副本，原 random 为空时取到 nullptr
        }
        return copies.at(head); // @15 空表时也能得到空指针
    }

    Node* create(const vector<int>& values, const vector<int>& random) { // @24 按下标还原随机链接
        vector<Node*> a(values.size()); // @25
        for (size_t i = 0; i < a.size(); ++i) a[i] = &nodes.emplace_back(values[i]); // @26
        for (size_t i = 0; i < a.size(); ++i) { // @27
            if (i + 1 < a.size()) a[i]->next = a[i+1]; // @28
            if (random[i] >= 0) a[i]->random = a[random[i]]; // @29
        }
        return a.empty() ? nullptr : a[0]; // @31
    }

    vector<vector<int>> encode(Node* head) { // @34 输出每个节点的值及其随机目标的下标
        unordered_map<Node*, int> pos; // @35 用副本地址定位下标
        for (Node* p = head; p; p = p->next) pos.emplace(p, int(pos.size())); // @36
        vector<vector<int>> rows; // @37
        for (Node* p = head; p; p = p->next) { // @38
            rows.push_back({p->val, p->random ? pos.at(p->random) : -1}); // @39
        }
        return rows; // @41
    }
};
%%
auto a = in.ints();
auto r = in.ints();
in.check(a.size() == r.size() && a.size() <= 24, "两行需等长，且最多 24 项");
for (int x : r) in.range(x, -1, int(a.size()) - 1);
return s.encode(s.copyRandomList(s.create(a, r)));
