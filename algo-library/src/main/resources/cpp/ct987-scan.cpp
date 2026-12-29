class Solution {
public:
    vector<bool> simulate(const vector<vector<int>>& events) { // @5
        vector<bool> out; // @6
        vector<vector<int>> saved; // @7
        for (const auto& e:events) { // @8
            int start = e[0], end = e[1]; // @9
            bool ok = true; // @10
            for (const auto& old:saved) { // @11
                if (start<old[1] && old[0]<end) { // @12
                    ok = false; // @13
                    break; // @14
                }
            }
            if (ok) { // @17
                saved.push_back(e); // @18
            }
            out.push_back(ok); // @20
        }
        return out; // @22
    }
};
%%
auto a=in.grid();
in.check(a.size()<=20,"最多 20 次预约。");
for(auto& x:a) in.check(x.size()==2 && x[0]>=0 && x[0]<x[1] && x[1]<=1000000000,"预约需要递增的合法起止时间。");
return s.simulate(a);
