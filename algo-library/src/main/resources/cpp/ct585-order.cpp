class Solution {
public:
    int pileBox(const vector<vector<int>>& box) { // @5
        auto a = box; // @6
        stable_sort(a.begin(),a.end(),[](const auto& u,const auto& v){return u[0]<v[0];}); // @7
        vector<int> dp(a.size()); // @8
        int best = 0; // @9
        for (int i = 0; i < int(a.size()); ++i) { // @10
            dp[i] = a[i][2]; // @11
            for (int j = 0; j < i; ++j) { // @12
                if (a[j][0] < a[i][0] && a[j][1] < a[i][1] && a[j][2] < a[i][2]) { // @13
                    dp[i] = max(dp[i], dp[j] + a[i][2]); // @14
                }
            }
            best = max(best, dp[i]); // @17
        }
        return best; // @19
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,14);
in.range(int(a[0].size()),3,3);
for(const auto& row:a) for(int v:row) in.range(v,1,100);
return s.pileBox(a);
