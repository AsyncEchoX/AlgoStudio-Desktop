class Solution {
public:
    struct ListNode { // @5
        int val; // @6
        ListNode* next = nullptr, *prev = nullptr, *child = nullptr; // @7
        explicit ListNode(int val) : val(val) {} // @8
    };
    deque<ListNode> pool; // 由解法对象管理节点的生命周期，向末尾添加不会使已有指针失效。
    ListNode* makeListNode(int val) { // 在节点池中构造节点。
        pool.emplace_back(val); // 就地保存新节点。
        return &pool.back(); // 返回新节点的稳定地址。
    }
    ListNode* flatten(ListNode* head) { // @10
        if (!head) { // @11
            return nullptr; // @12
        }
        vector<ListNode*> stack; // @14
        auto cur = head; // @15
        while (cur) { // @16
            if (cur->child) { // @17
                if (cur->next) { // @18
                    stack.push_back(cur->next); // @19
                }
                cur->next = cur->child; // @21
                cur->child = nullptr; // @22
            } else if (!cur->next && !stack.empty()) { // @23
                cur->next = stack.back(); // @24
                stack.pop_back(); // 删除已接回的栈顶。
            }
            if (cur->next) { // @26
                cur->next->prev = cur; // @27
            }
            cur = cur->next; // @29
        }
        return head; // @31
    }
};
%%
auto a=in.grid();
in.check(a.size()<=30,"至多 30 个节点。");
vector<Solution::ListNode*> nodes,tails(a.size()+1,nullptr);
for(int i=0;i<int(a.size());i++){
    auto v=a[i];
    in.check(v.size()==2 && v[1]>=-1 && v[1]<i,"每项为数值和先前父节点下标，顶层用 -1。");
    auto x=s.makeListNode(v[0]);
    nodes.push_back(x);
    int group=v[1]+1;
    x->prev=tails[group];
    if(x->prev) x->prev->next=x;
    else if(group>0) nodes[group-1]->child=x;
    tails[group]=x;
}
auto cur=s.flatten(nodes.empty()?nullptr:nodes.front());
Solution::ListNode* prev=nullptr;
set<Solution::ListNode*> unseen(nodes.begin(),nodes.end());
vector<int> out;
while(cur){
    in.check(unseen.erase(cur) && cur->prev==prev && !cur->child,"原节点、前驱或子链未正确修复。");
    out.push_back(cur->val);
    prev=cur;
    cur=cur->next;
}
in.check(unseen.empty(),"丢失原节点。");
return out;
