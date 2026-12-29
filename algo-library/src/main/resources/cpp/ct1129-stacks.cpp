class Solution {
public:
    vector<int> simulate(int cap,const vector<vector<int>>& ops) { // @5
        StackOfPlates st(cap); // @6
        vector<int> out; // @7
        for (const auto& op:ops) { // @8
            if (op[0]==1) { // @9
                st.push(op[1]); // @10
            } else if (op[0]==2) { // @11
                out.push_back(st.pop()); // @12
            } else { // @13
                out.push_back(st.popAt(op[1])); // @14
            }
        }
        return out; // @17
    }
    struct StackOfPlates { // @19
        int cap; // @20
        vector<vector<int>> piles; // @21
        StackOfPlates(int capacity) { // @22
            cap=capacity; // @23
        }
        void push(int x) { // @25
            if (cap>0) { // @26
                if (piles.empty() || int(piles.back().size())==cap) { // @27
                    piles.emplace_back(); // @28
                }
                piles.back().push_back(x); // @30
            }
        }
        int pop() { // @33
            return popAt(int(piles.size())-1); // @34
        }
        int popAt(int i) { // @36
            if (i<0 || i>=int(piles.size())) { // @37
                return -1; // @38
            }
            int value=piles[i].back(); // @40
            piles[i].pop_back(); // 读取后移除末项。
            if (piles[i].empty()) { // @41
                piles.erase(piles.begin()+i); // @42
            }
            return value; // @44
        }
    };
};
%%
int cap=in.range(in.num(),0,20);
auto ops=in.grid();
in.check(ops.size()<=40,"至多四十项。");
for(const auto& op:ops){
    in.check(op.size()==2,"每行两个数。");
    in.range(op[0],1,3);
    if(op[0]==2) in.range(op[1],0,0);
    if(op[0]==3) in.range(op[1],0,1000000);
}
return s.simulate(cap,ops);
