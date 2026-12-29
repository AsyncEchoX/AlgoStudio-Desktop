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
    vector<int> reversePrint(ListNode* head) { // @10

        vector<int> stack; // @12
        while (head) { // @13
            stack.push_back(head->val); // @14
            head = head->next; // @15
        }
        vector<int> out(stack.size()); // @17
        int i = 0; // @18
        while (!stack.empty()) { // @19
            out[i] = stack.back(); stack.pop_back(); // @20
            i++; // @21
        }
        return out; // @23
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
return s.reversePrint(head);
