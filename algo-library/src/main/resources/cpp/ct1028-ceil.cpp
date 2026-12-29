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
    vector<ListNode*> splitListToParts(ListNode* head,int k) { // @10
        vector<ListNode*> out(k,nullptr); // @11
        int left=0; // @12
        ListNode* cur=head; // @13
        while (cur) { // @14
            left++; // @15
            cur=cur->next; // @16
        }
        for (int i=0;i<k && left>0;i++) { // @18
            int groups=k-i; // @19
            int take=(left+groups-1)/groups; // @20
            out[i]=head; // @21
            ListNode* tail=head; // @22
            for (int j=1;j<take;j++) { // @23
                tail=tail->next; // @24
            }
            head=tail->next; // @26
            tail->next=nullptr; // @27
            left-=take; // @28
        }
        return out; // @30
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
Solution::ListNode* scanIn = head;
int sizeIn = 0;
while (scanIn != nullptr) {
    sizeIn += 1;
    in.check(sizeIn <= 40 && (-1000000 <= scanIn->val && scanIn->val <= 1000000), "链表至多 40 个节点，数值绝对值不超过一百万。"s);
    scanIn = scanIn->next;
}
int k=in.range(in.num(),1,50);
auto parts=s.splitListToParts(head,k);
vector<vector<int>> out;
for(auto h:parts){
    vector<int> row;
    for(;h;h=h->next){
        in.check(row.size()<40,"输出链表有环。");
        row.push_back(h->val);
    }
    out.push_back(row);
}
return out;
