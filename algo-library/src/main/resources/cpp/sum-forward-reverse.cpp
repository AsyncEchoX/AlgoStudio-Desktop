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
    ListNode* addTwoNumbers(ListNode* a, ListNode* b) { // @10
        ListNode* first = reverseList(a); // @11
        ListNode* second = reverseList(b); // @12
        ListNode* x = first; // @13
        ListNode* y = second; // @14
        ListNode* head = nullptr; // @15
        int carry = 0; // @16
        while (x != nullptr || y != nullptr || carry > 0) { // @17
            int total = carry; // @18
            if (x != nullptr) { // @19
                total += x->val; // @20
                x = x->next; // @21
            }
            if (y != nullptr) { // @23
                total += y->val; // @24
                y = y->next; // @25
            }
            ListNode* node = makeListNode(total % 10); // @27
            node->next = head; // @28
            head = node; // @29
            carry = total / 10; // @30
        }
        a = reverseList(first); // @32
        b = reverseList(second); // @33
        return head; // @34
    }

    ListNode* reverseList(ListNode* head) { // @37
        ListNode* prev = nullptr; // @38
        while (head != nullptr) { // @39
            ListNode* following = head->next; // @40
            head->next = prev; // @41
            prev = head; // @42
            head = following; // @43
        }
        return prev; // @45
    }
};
%%
auto aValues = in.ints();
in.check(aValues.size() <= 100, "链表最多 100 项。");
Solution::ListNode* a = nullptr;
for (int aIndex = int(aValues.size()) - 1; aIndex >= 0; --aIndex) {
    auto aChild = s.makeListNode(aValues[aIndex]);
    aChild->next = a;
    a = aChild;
}
auto bValues = in.ints();
in.check(bValues.size() <= 100, "链表最多 100 项。");
Solution::ListNode* b = nullptr;
for (int bIndex = int(bValues.size()) - 1; bIndex >= 0; --bIndex) {
    auto bChild = s.makeListNode(bValues[bIndex]);
    bChild->next = b;
    b = bChild;
}
in.check(a != nullptr && (a->val != 0 || a->next == nullptr), "链表非空，除零以外不能有前导零。"s);
Solution::ListNode* checka = a;
while (checka != nullptr) {
    in.check(0 <= checka->val && checka->val <= 9, "节点值应为十进制数字。"s);
    checka = checka->next;
}
in.check(b != nullptr && (b->val != 0 || b->next == nullptr), "链表非空，除零以外不能有前导零。"s);
Solution::ListNode* checkb = b;
while (checkb != nullptr) {
    in.check(0 <= checkb->val && checkb->val <= 9, "节点值应为十进制数字。"s);
    checkb = checkb->next;
}
auto nodeOut = s.addTwoNumbers(a, b);
vector<int> valuesOut;
while (nodeOut) {
    in.check(valuesOut.size() < 512, "返回的链表存在环。");
    valuesOut.push_back(nodeOut->val);
    nodeOut = nodeOut->next;
}
return valuesOut;
