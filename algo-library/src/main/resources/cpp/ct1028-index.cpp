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
        vector<ListNode*> nodes; // @12
        while (head) { // @13
            nodes.push_back(head); // @14
            head=head->next; // @15
        }
        int n=nodes.size(); // @17
        int base=n/k; // @18
        int extra=n%k; // @19
        for (int i=0;i<k;i++) { // @20
            int start=i*base+min(i,extra); // @21
            int end=(i+1)*base+min(i+1,extra); // @22
            if (start<end) { // @23
                out[i]=nodes[start]; // @24
                ListNode* tail=nodes[end-1]; // @25
                tail->next=nullptr; // @26
            }
        }
        return out; // @29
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
