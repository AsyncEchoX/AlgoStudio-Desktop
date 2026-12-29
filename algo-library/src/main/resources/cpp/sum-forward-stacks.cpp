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
        vector<int> leftStack = vector<int>(); // @11
        vector<int> rightStack = vector<int>(); // @12
        while (a != nullptr) { // @13
            leftStack.push_back(a->val); // @14
            a = a->next; // @15
        }
        while (b != nullptr) { // @17
            rightStack.push_back(b->val); // @18
            b = b->next; // @19
        }
        int carry = 0; // @21
        ListNode* head = nullptr; // @22
        while (int(leftStack.size()) > 0 || int(rightStack.size()) > 0 || carry > 0) { // @23
            int total = carry; // @24
            if (int(leftStack.size()) > 0) { // @25
                total += leftStack.back(); // @26
                leftStack.pop_back(); // @27
            }
            if (int(rightStack.size()) > 0) { // @29
                total += rightStack.back(); // @30
                rightStack.pop_back(); // @31
            }
            ListNode* node = makeListNode(total % 10); // @33
            node->next = head; // @34
            head = node; // @35
            carry = total / 10; // @36
        }
        return head; // @38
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
