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
    ListNode* sortOddEven(ListNode* head) { // @10
        ListNode* result = sortOddEvenRec(head); // @11
        return result; // @12
    }

    ListNode* sortOddEvenRec(ListNode* head) { // @15
        if (head == nullptr || head->next == nullptr) { // @16
            return head; // @17
        }
        ListNode* slow = head; // @19
        ListNode* fast = head->next; // @20
        while (fast != nullptr && fast->next != nullptr) { // @21
            slow = slow->next; // @22
            fast = fast->next->next; // @23
        }
        ListNode* right = slow->next; // @25
        slow->next = nullptr; // @26
        ListNode* a = sortOddEvenRec(head); // @27
        ListNode* b = sortOddEvenRec(right); // @28
        ListNode* dummy = makeListNode(0); // @29
        ListNode* tail = dummy; // @30
        while (a != nullptr && b != nullptr) { // @31
            if (a->val < b->val) { // @32
                tail->next = a; // @33
                a = a->next; // @34
            } else { // @35
                tail->next = b; // @36
                b = b->next; // @37
            }
            tail = tail->next; // @39
        }
        tail->next = a != nullptr ? a : b; // @41
        return dummy->next; // @42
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
Solution::ListNode* cur = head;
bool odd = true;
while (cur != nullptr && cur->next != nullptr && cur->next->next != nullptr) {
    in.check(odd ? cur->val <= cur->next->next->val : cur->val >= cur->next->next->val, "请检查奇数位是否递增、偶数位是否递减。"s);
    odd = !odd;
    cur = cur->next;
}
auto nodeOut = s.sortOddEven(head);
vector<int> valuesOut;
while (nodeOut) {
    in.check(valuesOut.size() < 512, "返回的链表存在环。");
    valuesOut.push_back(nodeOut->val);
    nodeOut = nodeOut->next;
}
return valuesOut;
