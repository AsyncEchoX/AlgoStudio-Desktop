class Solution {
public:
    vector<bool> simulate(const vector<vector<int>>& ops) { // @5
        vector<bool> out; // @6
        unordered_map<long long,int> count; // @7
        vector<int> keys; // @8
        for (const auto& op:ops) { // @9
            int v = op[1]; // @10
            if (op[0]==0) { // @11
                if (!count.count(v)) { // @12
                    keys.push_back(v); // @13
                }
                count[v]++; // @15
            } else { // @16
                bool ok = false; // @17
                for (int x:keys) { // @18
                    long long need = 1LL*v-x; // @19
                    int copies = count.count(need)?count.at(need):0; // @20
                    if (copies>(x==need?1:0)) { // @21
                        ok = true; // @22
                        break; // @23
                    }
                }
                out.push_back(ok); // @26
            }
        }
        return out; // @29
    }
};
%%
auto ops=in.grid();
in.check(ops.size()<=24,"课堂至多 24 条指令。");
for(const auto& op:ops){ in.check(op.size()==2 && (op[0]==0 || op[0]==1),"操作用 0 添加或 1 查询。");
if(op[0]==0) in.range(op[1],-100000,100000);
} return s.simulate(ops);
