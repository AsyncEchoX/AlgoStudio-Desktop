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
        int n = 0; // @13
        while (cur) { // @14
            n++; // @15
            cur = cur->next; // @16
        }
        int weight = 1 << (n-1); // @18
        cur = head; // @19
        while (cur) { // @20
            value += cur->val*weight; // @21
            weight /= 2; // @22
            cur = cur->next; // @23
        }
        return value; // @25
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
