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
    ListNode* removeZeroSumSublists(ListNode* head) { // @10
        ListNode* dummy = makeListNode(0); // @11
        dummy->next = head; // @12
        ListNode* prev = dummy; // @13
        while (prev != nullptr) { // @14
            int total = 0; // @15
            ListNode* end = prev; // @16
            ListNode* scan = prev->next; // @17
            while (scan != nullptr) { // @18
                total += scan->val; // @19
                if (total == 0) { // @20
                    end = scan; // @21
                }
                scan = scan->next; // @23
            }
            prev->next = end->next; // @25
            prev = prev->next; // @26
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
    in.check(sizeIn <= 40 && (-1000000 <= scanIn->val && scanIn->val <= 1000000), "链表至多 40 个节点，数值绝对值不超过一百万。"s);
    scanIn = scanIn->next;
}
auto nodeOut = s.removeZeroSumSublists(head);
vector<int> valuesOut;
while (nodeOut) {
    in.check(valuesOut.size() < 512, "返回的链表存在环。");
    valuesOut.push_back(nodeOut->val);
    nodeOut = nodeOut->next;
}
return valuesOut;
