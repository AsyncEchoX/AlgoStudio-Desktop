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
    ListNode* removeDuplicateNodes(ListNode* head) { // @10
        ListNode* cur = head; // @11
        while (cur) { // @12
            ListNode* scan = cur; // @13
            while (scan->next) { // @14
                if (scan->next->val == cur->val) { // @15
                    scan->next = scan->next->next; // @16
                } else { // @17
                    scan = scan->next; // @18
                }
            }
            cur = cur->next; // @21
        }
        return head; // @23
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
    in.check(sizeIn <= 40 && (0 <= scanIn->val && scanIn->val <= 20000), "链表至多 40 个节点，数值在 0 至 20000 之间。"s);
    scanIn = scanIn->next;
}
auto nodeOut = s.removeDuplicateNodes(head);
vector<int> valuesOut;
while (nodeOut) {
    in.check(valuesOut.size() < 512, "返回的链表存在环。");
    valuesOut.push_back(nodeOut->val);
    nodeOut = nodeOut->next;
}
return valuesOut;
