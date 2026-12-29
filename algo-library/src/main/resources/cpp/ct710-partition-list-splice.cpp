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
    ListNode* partition(ListNode* head, int x) { // @10
        ListNode* dummy = makeListNode(0); // @11
        dummy->next = head; // @12
        ListNode* boundary = dummy; // @13
        while (boundary->next != nullptr && boundary->next->val < x) { // @14
            boundary = boundary->next; // @15
        }
        ListNode* prev = boundary->next; // @17
        if (prev == nullptr) { // @18
            return dummy->next; // @19
        }
        while (prev->next != nullptr) { // @21
            ListNode* cur = prev->next; // @22
            if (cur->val < x) { // @23
                prev->next = cur->next; // @24
                cur->next = boundary->next; // @25
                boundary->next = cur; // @26
                boundary = cur; // @27
            } else { // @28
                prev = cur; // @29
            }
        }
        return dummy->next; // @32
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
auto x = in.num();
auto nodeOut = s.partition(head, x);
vector<int> valuesOut;
while (nodeOut) {
    in.check(valuesOut.size() < 512, "返回的链表存在环。");
    valuesOut.push_back(nodeOut->val);
    nodeOut = nodeOut->next;
}
return valuesOut;
