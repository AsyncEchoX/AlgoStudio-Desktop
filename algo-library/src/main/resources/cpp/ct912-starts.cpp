class Solution {
public:
    vector<int> simulate(const vector<vector<int>>& a) { // @5
        int n = a.size(); // @6
        vector<int> out(n); // @7
        vector<int> count(n); // @8
        int best = 0; // @9
        for (int i=0;i<n;i++) { // @10
            int l = a[i][0]; // @11
            int r = a[i][1]; // @12
            count[i] = 1; // @13
            for (int j=0;j<i;j++) { // @14
                if (l<=a[j][0] && a[j][0]<r) { // @15
                    count[j]++; // @16
                    best = max(best,count[j]); // @17
                }
                if (a[j][0]<=l && l<a[j][1]) { // @19
                    count[i]++; // @20
                }
            }
            best = max(best,count[i]); // @23
            out[i] = best; // @24
        }
        return out; // @26
    }
};
%%
auto a=in.grid();
in.check(a.size()<=20,"最多 20 次预约。");
for(auto& x:a) in.check(x.size()==2 && x[0]>=0 && x[0]<x[1] && x[1]<=1000000000,"预约需要递增的合法起止时间。");
return s.simulate(a);
