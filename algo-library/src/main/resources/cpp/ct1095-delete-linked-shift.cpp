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
    void deleteNode(ListNode* node) { // @10
        ListNode* cur = node; // @11
        while (cur->next != nullptr) { // @12
            int value = cur->next->val; // @13
            cur->val = value; // @14
            if (cur->next->next == nullptr) { // @15
                cur->next = nullptr; // @16
                break; // @17
            }
            cur = cur->next; // @19
        }
        return; // @21
    }
};
%%
auto raw=in.ints();
int targetIn=in.num();
in.check(raw.size()>=3 && raw.size()<=40,"输入链表长度为 3 至 40。");
unordered_set<int> keysIn;
Solution::ListNode* head=nullptr;
Solution::ListNode* node=nullptr;
for(int jIn=int(raw.size())-1;jIn>=0;--jIn){
    in.check(keysIn.insert(raw[jIn]).second,"节点值应互不相同。");
    auto nextIn=s.makeListNode(raw[jIn]);
    nextIn->next=head;
    head=nextIn;
    if(head->val==targetIn)node=head;
}
in.check(node && node!=head && node->next,"只能删除链表中存在的非首非尾节点。");
s.deleteNode(node);
vector<int> valuesOut;
for(auto curOut=head;curOut;curOut=curOut->next)valuesOut.push_back(curOut->val);
return valuesOut;
