class Solution {
public:
    struct ListNode { // @5
        int val; // @6
        ListNode* next = nullptr, *prev = nullptr; // @7
        explicit ListNode(int val) : val(val) {} // @8
    };
    deque<ListNode> pool; // 由解法对象管理节点的生命周期，向末尾添加不会使已有指针失效。
    ListNode* makeListNode(int val) { // 在节点池中构造节点。
        pool.emplace_back(val); // 就地保存新节点。
        return &pool.back(); // 返回新节点的稳定地址。
    }
    ListNode* reverseList(ListNode* head) { // @10
        ListNode* cur = head; // @11
        ListNode* result = nullptr; // @12
        while (cur) { // @13
            ListNode* next = cur->next; // @14
            cur->next = cur->prev; // @15
            cur->prev = next; // @16
            result = cur; // @17
            cur = next; // @18
        }
        return result; // @20
    }
};
%%
auto a=in.ints();
in.check(a.size()<=40,"至多 40 个节点。");
vector<Solution::ListNode*> nodes;
Solution::ListNode* prev=nullptr;
for(int x:a){
    auto node=s.makeListNode(x);
    nodes.push_back(node);
    node->prev=prev;
    if(prev) prev->next=node;
    prev=node;
}
auto cur=s.reverseList(nodes.empty()?nullptr:nodes.front());
vector<int> out;
while(cur){
    size_t k=out.size();
    in.check(k<nodes.size() && cur==nodes[nodes.size()-1-k] && cur->prev==(k?nodes[nodes.size()-k]:nullptr),"反转后双向链接不正确。");
    out.push_back(cur->val);
    cur=cur->next;
}
in.check(out.size()==nodes.size(),"缺少节点。");
return out;
