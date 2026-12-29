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
        ListNode* odd = head; // @14
        ListNode* even = head->next; // @15
        ListNode* firstEven = even; // @16
        while (even != nullptr && even->next != nullptr) { // @17
            odd->next = even->next; // @18
            odd = odd->next; // @19
            even->next = odd->next; // @20
            even = even->next; // @21
        }
        odd->next = firstEven; // @23
        return head; // @24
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
