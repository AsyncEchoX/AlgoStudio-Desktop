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
    ListNode* rotateRight(ListNode* head, int k) { // @10
        if (head == nullptr) { // @11
            return nullptr; // @12
        }
        int n = 1; // @14
        ListNode* tail = head; // @15
        while (tail->next != nullptr) { // @16
            n += 1; // @17
            tail = tail->next; // @18
        }
        k %= n; // @20
        if (k == 0) { // @21
            return head; // @22
        }
        tail->next = head; // @24
        ListNode* end = head; // @25
        for (int i = 0; i < n - k - 1; ++i) { // @26
            end = end->next; // @27
        }
        ListNode* result = end->next; // @29
        end->next = nullptr; // @30
        return result; // @31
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
auto k = in.num();
in.check(k >= 0, "移动次数应为非负整数。"s);
auto nodeOut = s.rotateRight(head, k);
vector<int> valuesOut;
while (nodeOut) {
    in.check(valuesOut.size() < 512, "返回的链表存在环。");
    valuesOut.push_back(nodeOut->val);
    nodeOut = nodeOut->next;
}
return valuesOut;
