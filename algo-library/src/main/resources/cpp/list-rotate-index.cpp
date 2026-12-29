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
        vector<ListNode*> nodes = vector<ListNode*>(); // @11
        ListNode* cur = head; // @12
        while (cur != nullptr) { // @13
            nodes.push_back(cur); // @14
            cur = cur->next; // @15
        }
        int n = int(nodes.size()); // @17
        if (n == 0 || k % n == 0) { // @18
            return head; // @19
        }
        int pos = n - k % n; // @21
        nodes[pos - 1]->next = nullptr; // @22
        nodes[n - 1]->next = head; // @23
        return nodes[pos]; // @24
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
