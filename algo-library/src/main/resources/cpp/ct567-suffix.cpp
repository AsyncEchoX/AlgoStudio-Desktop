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
        auto result = visit(head, val); // @11
        return result; // @12
    }

    ListNode* visit(ListNode* node, int val) { // @15
        if (!node) { // @16
            return nullptr; // @17
        }
        if (node->val == val) { // @19
            return node->next; // @20
        }
        node->next = visit(node->next, val); // @22
        return node; // @23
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
