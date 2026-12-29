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
    int kthToLast(ListNode* head, int k) { // @10
        int length = 0; // @11
        ListNode* cur = head; // @12
        while (cur != nullptr) { // @13
            length += 1; // @14
            cur = cur->next; // @15
        }
        int index = length - k; // @17
        cur = head; // @18
        for (int i = 0; i < index; ++i) { // @19
            cur = cur->next; // @20
        }
        return cur->val; // @22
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
auto k = in.num();
Solution::ListNode* scanIn = head;
int sizeIn = 0;
while (scanIn != nullptr) {
    sizeIn += 1;
    scanIn = scanIn->next;
}
in.check(1 <= k && k <= sizeIn, "k 必须在 1 至链表长度之间。"s);
return s.kthToLast(head, k);
