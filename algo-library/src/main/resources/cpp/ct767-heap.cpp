class Solution {
public:
    vector<int> simulate(int n,const vector<vector<int>>& ops) { // @5
        vector<vector<int>> stacks; // @6
        vector<int> out; // @7
        priority_queue<int,vector<int>,greater<int>> free; // @8
        int right = -1; // @9
        for (const auto& p : ops) { // @10
            if (p[0]==1) { // @11
                int i = free.empty() ? int(stacks.size()) : free.top(); // @12
                if (!free.empty()) free.pop(); // 取出待重新判定的编号。
                if (i==int(stacks.size())) { // @13
                    stacks.emplace_back(); // @14
                }
                stacks[i].push_back(p[1]); // @16
                if (int(stacks[i].size())<n) { // @17
                    free.push(i); // @18
                }
                right=max(right,i); // @20
            } else { // @21
                int i = p[0]==0 ? right : p[1]; // @22
                int value = -1; // @23
                if (i>=0 && i<int(stacks.size()) && !stacks[i].empty()) { // @24
                    value = stacks[i].back(); // @25
                    stacks[i].pop_back(); // 删除栈顶。
                    if (int(stacks[i].size())==n-1) { // @26
                        free.push(i); // @27
                    }
                }
                while (right>=0 && stacks[right].empty()) { // @30
                    right--; // @31
                }
                out.push_back(value); // @33
            }
        }
        return out; // @36
    }
};
%%
int n=in.range(in.num(),1,30);
auto ops=in.grid();
in.check(ops.size()<=60,"最多 60 条指令。");
for(const auto& p:ops) in.check(p.size()==2 && (p[0]==0 && p[1]==0 || p[0]==1 && p[1]>=1 && p[1]<=20000 || p[0]==2 && p[1]>=0 && p[1]<=100000),"操作参数无效。");
return s.simulate(n,ops);
