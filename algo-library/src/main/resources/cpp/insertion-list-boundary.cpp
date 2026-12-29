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
    ListNode* insertionSortList(ListNode* head) { // @10
        ListNode* dummy = makeListNode(0); // @11
        dummy->next = head; // @12
        ListNode* tail = head; // @13
        while (tail != nullptr && tail->next != nullptr) { // @14
            ListNode* node = tail->next; // @15
            if (tail->val <= node->val) { // @16
                tail = node; // @17
                continue; // @18
            }
            ListNode* prev = dummy; // @20
            while (prev->next->val <= node->val) { // @21
                prev = prev->next; // @22
            }
            tail->next = node->next; // @24
            node->next = prev->next; // @25
            prev->next = node; // @26
        }
        return dummy->next; // @28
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
Solution::ListNode* scanIn = head;
int sizeIn = 0;
while (scanIn != nullptr) {
    sizeIn += 1;
    scanIn = scanIn->next;
}
in.check(sizeIn <= 32, "插入排序演示至多 32 个节点。"s);
auto nodeOut = s.insertionSortList(head);
vector<int> valuesOut;
while (nodeOut) {
    in.check(valuesOut.size() < 512, "返回的链表存在环。");
    valuesOut.push_back(nodeOut->val);
    nodeOut = nodeOut->next;
}
return valuesOut;
