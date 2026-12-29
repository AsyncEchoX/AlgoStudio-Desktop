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
    vector<int> simulate(const vector<vector<int>>& ops) { // @10
        auto head = makeListNode(0); // @11
        int size = 0; // @12
        vector<int> out; // @13
        auto tail = makeListNode(0); // @14
        head->next = tail; // @15
        tail->prev = head; // @16
        for (const auto& p : ops) { // @17
            int op = p[0]; // @18
            int i = op==2 ? size : p[1]; // @19
            if (i>size || (i==size && (op==0 || op==4))) { // @20
                if (op==0) { // @21
                    out.push_back(-1); // @22
                }
            } else { // @24
                auto prev = head; // @25
                if (i <= size-i) { // @26
                    for (int k=0;k<i;k++) { // @27
                        prev = prev->next; // @28
                    }
                } else { // @30
                    prev = tail; // @31
                    for (int k=size; k>=i; k--) { // @32
                        prev = prev->prev; // @33
                    }
                }
                if (op==0) { // @36
                    out.push_back(prev->next->val); // @37
                } else if (op==4) { // @38
                    prev->next = prev->next->next; // @39
                    prev->next->prev = prev; // @40
                    size--; // @41
                } else { // @42
                    auto node = makeListNode(p[2]); // @43
                    node->next = prev->next; // @44
                    node->prev = prev; // @45
                    node->next->prev = node; // @46
                    prev->next = node; // @47
                    size++; // @48
                }
            }
        }
        return out; // @52
    }
};
%%
auto ops=in.grid();
in.check(ops.size()<=60,"最多 60 条指令。");
for(const auto& p:ops) in.check(p.size()==3 && ((p[0]==0 || p[0]==4) && p[2]==0 || (p[0]==1 || p[0]==2) && p[1]==0 || p[0]==3) && p[1]>=0 && p[1]<=1000 && p[2]>=0 && p[2]<=1000,"操作参数无效。");
return s.simulate(ops);
