class Solution {
public:
    vector<int> simulate(int n,const vector<vector<int>>& ops) { // @5
        vector<vector<int>> stacks; // @6
        vector<int> out; // @7
        for (const auto& p : ops) { // @8
            if (p[0]==1) { // @9
                int i = 0; // @10
                while (i<int(stacks.size()) && int(stacks[i].size())==n) { // @11
                    i++; // @12
                }
                if (i==int(stacks.size())) { // @14
                    stacks.emplace_back(); // @15
                }
                stacks[i].push_back(p[1]); // @17
            } else { // @18
                int right=int(stacks.size())-1; // @19
                if (p[0]==0) { // @20
                    while (right>=0 && stacks[right].empty()) { // @21
                        right--; // @22
                    }
                }
                int i = p[0]==0 ? right : p[1]; // @25
                int value = -1; // @26
                if (i>=0 && i<int(stacks.size()) && !stacks[i].empty()) { // @27
                    value = stacks[i].back(); // @28
                    stacks[i].pop_back(); // 删除栈顶。
                }
                out.push_back(value); // @30
            }
        }
        return out; // @33
    }
};
%%
int n=in.range(in.num(),1,30);
auto ops=in.grid();
in.check(ops.size()<=60,"最多 60 条指令。");
for(const auto& p:ops) in.check(p.size()==2 && (p[0]==0 && p[1]==0 || p[0]==1 && p[1]>=1 && p[1]<=20000 || p[0]==2 && p[1]>=0 && p[1]<=100000),"操作参数无效。");
return s.simulate(n,ops);
