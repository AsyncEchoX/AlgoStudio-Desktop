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
        int m = length(a); // @11
        int n = length(b); // @12
        ListNode* dummy = makeListNode(0); // @13
        ListNode* tail = dummy; // @14
        ListNode* last = dummy; // @15
        while (m > 0 || n > 0) { // @16
            int total = 0; // @17
            int width = std::max(m, n); // @18
            if (m == width) { // @19
                total += a->val; // @20
                a = a->next; // @21
                m -= 1; // @22
            }
            if (n == width) { // @24
                total += b->val; // @25
                b = b->next; // @26
                n -= 1; // @27
            }
            if (total >= 10) { // @29
                last->val += 1; // @30
                ListNode* cur = last->next; // @31
                while (cur != nullptr) { // @32
                    cur->val = 0; // @33
                    cur = cur->next; // @34
                }
                total -= 10; // @36
            }
            tail->next = makeListNode(total); // @38
            tail = tail->next; // @39
            if (total != 9) { // @40
                last = tail; // @41
            }
        }
        return dummy->val != 0 ? dummy : dummy->next; // @44
    }

    int length(ListNode* head) { // @47
        int n = 0; // @48
        while (head != nullptr) { // @49
            head = head->next; // @50
            n += 1; // @51
        }
        return n; // @53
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
