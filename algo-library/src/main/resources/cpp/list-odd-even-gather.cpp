class Solution {
public:
    struct ListNode { // @5
        int val; // @6
        ListNode* next = nullptr; // @7
        explicit ListNode(int val) : val(val) {} // @8
    };
    deque<ListNode> pool; // 由解法对象管理节点的生命周期，向末尾添加不会使已有指针失效。
    ListNode* makeListNode(int val) { // 在节点池中构造节点。
        pool.emplace_back(val); // 就地保存新节点。
        return &pool.back(); // 返回新节点的稳定地址。
    }
    ListNode* oddEvenList(ListNode* head) { // @10
        if (head == nullptr) { // @11
            return nullptr; // @12
        }
        vector<ListNode*> nodes = vector<ListNode*>(); // @14
        ListNode* cur = head; // @15
        while (cur != nullptr) { // @16
            nodes.push_back(cur); // @17
            cur = cur->next; // @18
        }
        ListNode* dummy = makeListNode(0); // @20
        ListNode* tail = dummy; // @21
        for (int start = 0; start < 2; ++start) { // @22
            for (int i = start; i < int(nodes.size()); i += 2) { // @23
                tail->next = nodes[i]; // @24
                tail = tail->next; // @25
            }
        }
        tail->next = nullptr; // @28
        return dummy->next; // @29
    }
};
%%
auto headValues = in.ints();
in.check(headValues.size() <= 100, "链表最多 100 项。");
Solution::ListNode* head = nullptr;
for (int headIndex = int(headValues.size()) - 1; headIndex >= 0; --headIndex) {
    auto headChild = s.makeListNode(headValues[headIndex]);
    headChild->next = head;
    head = headChild;
}
auto nodeOut = s.oddEvenList(head);
vector<int> valuesOut;
while (nodeOut) {
    in.check(valuesOut.size() < 512, "返回的链表存在环。");
    valuesOut.push_back(nodeOut->val);
    nodeOut = nodeOut->next;
}
return valuesOut;
