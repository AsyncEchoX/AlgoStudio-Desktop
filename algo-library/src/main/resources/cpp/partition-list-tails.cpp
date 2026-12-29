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
        ListNode* small = makeListNode(0); // @11
        ListNode* large = makeListNode(0); // @12
        ListNode* low = small; // @13
        ListNode* high = large; // @14
        while (head != nullptr) { // @15
            ListNode* nxt = head->next; // @16
            head->next = nullptr; // @17
            if (head->val < x) { // @18
                low->next = head; // @19
                low = head; // @20
            } else { // @21
                high->next = head; // @22
                high = head; // @23
            }
            head = nxt; // @25
        }
        low->next = large->next; // @27
        return small->next; // @28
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
