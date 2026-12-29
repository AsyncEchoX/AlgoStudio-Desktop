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
    ListNode* mergeInBetween(ListNode* head, int a, int b, ListNode* other) { // @10
        auto prev = head; // @11
        for (int i = 1; i < a; i++) { // @12
            prev = prev->next; // @13
        }
        auto after = prev->next; // @15
        for (int i = a; i <= b; i++) { // @16
            after = after->next; // @17
        }
        auto tail = other; // @19
        while (tail->next) { // @20
            tail = tail->next; // @21
        }
        tail->next = after; // @23
        prev->next = other; // @24
        return head; // @25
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
int a = in.num(), b = in.num();

auto otherValues = in.ints();
in.check(otherValues.size() <= 100, "链表最多 100 项。");
Solution::ListNode* other = nullptr;
for (int otherIndex = int(otherValues.size()) - 1; otherIndex >= 0; --otherIndex) {
    auto otherChild = s.makeListNode(otherValues[otherIndex]);
    otherChild->next = other;
    other = otherChild;
}
in.check(1<=a && a<=b && b<int(headValues.size())-1 && other && headValues.size()+otherValues.size()<=40, "请保留首尾，第二条链非空，总长至多 40。");
auto nodeOut = s.mergeInBetween(head,a,b,other);
vector<int> valuesOut;
while (nodeOut) {
    in.check(valuesOut.size() < 512, "返回的链表存在环。");
    valuesOut.push_back(nodeOut->val);
    nodeOut = nodeOut->next;
}
return valuesOut;
