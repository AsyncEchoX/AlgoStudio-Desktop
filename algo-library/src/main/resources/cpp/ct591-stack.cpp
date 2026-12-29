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
    vector<int> nextLargerNodes(ListNode* head) { // @10
        vector<int> out; // @11
        auto cur = head; // @12
        vector<int> seen; // @13
        vector<int> stack; // @14
        while (cur) { // @15
            int x = cur->val; // @16
            while (!stack.empty() && seen[stack.back()] < x) { // @17
                int i = stack.back(); // @18
                stack.pop_back(); // 移除栈顶位置。
                out[i] = x; // @19
            }
            stack.push_back(int(seen.size())); // @21
            seen.push_back(x); // @22
            out.push_back(0); // @23
            cur = cur->next; // @24
        }
        return out; // @26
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
in.check(headValues.size()<=40,"最多 40 项。");
for(int a:headValues) in.range(a,1,1000000000);
return s.nextLargerNodes(head);
