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
    ListNode* plusOne(ListNode* head) { // @10
        ListNode* dummy = makeListNode(0); // @11
        dummy->next = head; // @12
        ListNode* last = dummy; // @13
        ListNode* cur = head; // @14
        while (cur != nullptr) { // @15
            if (cur->val != 9) { // @16
                last = cur; // @17
            }
            cur = cur->next; // @19
        }
        last->val = last->val + 1; // @21
        cur = last->next; // @22
        while (cur != nullptr) { // @23
            cur->val = 0; // @24
            cur = cur->next; // @25
        }
        return dummy->val == 1 ? dummy : head; // @27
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
in.check(head != nullptr && (head->val != 0 || head->next == nullptr), "需要非空链表且无多余前导零。"s);
Solution::ListNode* currentIn = head;
int sizeIn = 0;
while (currentIn != nullptr) {
    sizeIn += 1;
    in.check(sizeIn <= 48 && (0 <= currentIn->val && currentIn->val <= 9), "至多 48 个节点，节点值在 0 至 9 之间。"s);
    currentIn = currentIn->next;
}
auto nodeOut = s.plusOne(head);
vector<int> valuesOut;
while (nodeOut) {
    in.check(valuesOut.size() < 512, "返回的链表存在环。");
    valuesOut.push_back(nodeOut->val);
    nodeOut = nodeOut->next;
}
return valuesOut;
