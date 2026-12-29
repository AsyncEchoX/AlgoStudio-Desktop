class Solution {
public:
    vector<int> simulate(const vector<vector<int>>& ops) { // @5
        vector<int> out; // @6
        vector<bool> present(1000001); // @7
        for (const auto& op : ops) { // @8
            int key = op[1]; // @9
            bool before = present[key]; // @10
            if (op[0] == 0) { // @11
                out.push_back(before ? 1 : 0); // @12
            } else { // @13
                present[key] = op[0] == 1; // @14
            }
        }
        return out; // @17
    }
};
%%
auto a=in.grid();
in.check(a.size()<=48,"至多 48 项。");
for(auto& p:a) in.check(p.size()==2 && p[0]>=0 && p[0]<=2 && p[1]>=0 && p[1]<=1000000,"操作或键无效。");
return s.simulate(a);
