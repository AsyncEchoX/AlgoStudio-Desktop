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
    vector<int> simulate(const vector<vector<int>>& ops) { // @10
        auto head = makeListNode(0); // @11
        int size = 0; // @12
        vector<int> out; // @13
        for (const auto& p : ops) { // @14
            int op = p[0]; // @15
            int i = op==2 ? size : p[1]; // @16
            if (i>size || (i==size && (op==0 || op==4))) { // @17
                if (op==0) { // @18
                    out.push_back(-1); // @19
                }
            } else { // @21
                auto prev = head; // @22
                for (int k=0;k<i;k++) { // @23
                    prev = prev->next; // @24
                }
                if (op==0) { // @26
                    out.push_back(prev->next->val); // @27
                } else if (op==4) { // @28
                    prev->next = prev->next->next; // @29
                    size--; // @30
                } else { // @31
                    auto node = makeListNode(p[2]); // @32
                    node->next = prev->next; // @33
                    prev->next = node; // @34
                    size++; // @35
                }
            }
        }
        return out; // @39
    }
};
%%
auto ops=in.grid();
in.check(ops.size()<=60,"最多 60 条指令。");
for(const auto& p:ops) in.check(p.size()==3 && ((p[0]==0 || p[0]==4) && p[2]==0 || (p[0]==1 || p[0]==2) && p[1]==0 || p[0]==3) && p[1]>=0 && p[1]<=1000 && p[2]>=0 && p[2]<=1000,"操作参数无效。");
return s.simulate(ops);
