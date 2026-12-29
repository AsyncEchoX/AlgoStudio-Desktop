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
        unordered_map<int, ListNode*> last = unordered_map<int, ListNode*>(); // @13
        int prefix = 0; // @14
        ListNode* cur = dummy; // @15
        while (cur != nullptr) { // @16
            prefix += cur->val; // @17
            last[prefix] = cur; // @18
            cur = cur->next; // @19
        }
        prefix = 0; // @21
        cur = dummy; // @22
        while (cur != nullptr) { // @23
            prefix += cur->val; // @24
            ListNode* end = last[prefix]; // @25
            cur->next = end->next; // @26
            cur = cur->next; // @27
        }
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
