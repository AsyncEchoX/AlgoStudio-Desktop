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
    ListNode* deleteNode(ListNode* head, int val) { // @10
        auto dummy = makeListNode(0); // @11
        dummy->next = head; // @12
        auto prev = dummy; // @13
        while (prev->next) { // @14
            if (prev->next->val == val) { // @15
                prev->next = prev->next->next; // @16
                break; // @17
            } else { // @18
                prev = prev->next; // @19
            }
        }
        return dummy->next; // @22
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
int val=in.num();
in.check(set<int>(headValues.begin(), headValues.end()).size()==headValues.size(),"节点值须互异。");
auto nodeOut = s.deleteNode(head, val);
vector<int> valuesOut;
while (nodeOut) {
    in.check(valuesOut.size() < 512, "返回的链表存在环。");
    valuesOut.push_back(nodeOut->val);
    nodeOut = nodeOut->next;
}
return valuesOut;
