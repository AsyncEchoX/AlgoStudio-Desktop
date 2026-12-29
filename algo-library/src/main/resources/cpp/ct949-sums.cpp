class Solution {
public:
    vector<bool> simulate(const vector<vector<int>>& ops) { // @5
        vector<bool> out; // @6
        vector<int> values; // @7
        unordered_set<int> sums; // @8
        for (const auto& op:ops) { // @9
            int v = op[1]; // @10
            if (op[0]==0) { // @11
                for (int x:values) { // @12
                    int sum = x+v; // @13
                    sums.insert(sum); // @14
                }
                values.push_back(v); // @16
            } else { // @17
                bool ok = sums.count(v)>0; // @18
                out.push_back(ok); // @19
            }
        }
        return out; // @22
    }
};
%%
auto ops=in.grid();
in.check(ops.size()<=24,"课堂至多 24 条指令。");
for(const auto& op:ops){ in.check(op.size()==2 && (op[0]==0 || op[0]==1),"操作用 0 添加或 1 查询。");
if(op[0]==0) in.range(op[1],-100000,100000);
} return s.simulate(ops);
