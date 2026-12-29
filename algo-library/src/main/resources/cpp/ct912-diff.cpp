class Solution {
public:
    vector<int> simulate(const vector<vector<int>>& a) { // @5
        int n = a.size(); // @6
        vector<int> out(n); // @7
        map<int,int> delta; // @8
        for (int i=0;i<n;i++) { // @9
            int l = a[i][0]; // @10
            int r = a[i][1]; // @11
            delta[l]++; // @12
            delta[r]--; // @13
            int active = 0, best = 0; // @14
            for (const auto& item:delta) { // @15
                active += item.second; // @16
                best = max(best,active); // @17
            }
            out[i] = best; // @19
        }
        return out; // @21
    }
};
%%
auto a=in.grid();
in.check(a.size()<=20,"最多 20 次预约。");
for(auto& x:a) in.check(x.size()==2 && x[0]>=0 && x[0]<x[1] && x[1]<=1000000000,"预约需要递增的合法起止时间。");
return s.simulate(a);
