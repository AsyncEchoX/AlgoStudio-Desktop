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
    int getDecimalValue(ListNode* head) { // @10
        int value = 0; // @11
        ListNode* cur = head; // @12
        while (cur) { // @13
            value *= 2; // @14
            value += cur->val; // @15
            cur = cur->next; // @16
        }
        return value; // @18
    }
};
%%
auto headValues = in.ints();
in.check(!headValues.empty() && headValues.size()<=30, "链表长度为 1 至 30。");
Solution::ListNode* head = nullptr;
for (int headIndex = int(headValues.size()) - 1; headIndex >= 0; --headIndex) {
    auto headChild = s.makeListNode(headValues[headIndex]);
    headChild->next = head;
    head = headChild;
}
for(int x:headValues) in.range(x,0,1);
return s.getDecimalValue(head);
