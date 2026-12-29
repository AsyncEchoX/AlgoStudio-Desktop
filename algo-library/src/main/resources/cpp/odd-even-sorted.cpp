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
        ListNode* odd = makeListNode(0); // @11
        ListNode* tail = odd; // @12
        ListNode* even = nullptr; // @13
        bool isOdd = true; // @14
        while (head != nullptr) { // @15
            ListNode* following = head->next; // @16
            if (isOdd) { // @17
                tail->next = head; // @18
                tail = head; // @19
                tail->next = nullptr; // @20
            } else { // @21
                head->next = even; // @22
                even = head; // @23
            }
            isOdd = !isOdd; // @25
            head = following; // @26
        }
        ListNode* first = odd->next; // @28
        tail = odd; // @29
        while (first != nullptr && even != nullptr) { // @30
            if (first->val <= even->val) { // @31
                tail->next = first; // @32
                first = first->next; // @33
            } else { // @34
                tail->next = even; // @35
                even = even->next; // @36
            }
            tail = tail->next; // @38
        }
        tail->next = first != nullptr ? first : even; // @40
        return odd->next; // @41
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
