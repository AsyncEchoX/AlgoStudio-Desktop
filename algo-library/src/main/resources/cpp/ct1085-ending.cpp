class Solution {
public:
    int maxDistance(vector<int>& pos, int m) { // @5
        int n = int(pos.size()); // @6
        sort(pos.begin(), pos.end()); // @7
        int span = pos[n - 1] - pos[0]; // @8
        vector<int> dp(n); // @9
        for (int i = 0; i < n; ++i) { // @10
            dp[i] = span; // @11
        }
        for (int t = 2; t < m + 1; ++t) { // @13
            vector<int> next(n); // @14
            for (int i = t - 1; i < n; ++i) { // @15
                for (int j = t - 2; j < i; ++j) { // @16
                    int value = min(dp[j], pos[i] - pos[j]); // @17
                    next[i] = max(next[i], value); // @18
                }
            }
            dp.swap(next); // @21
        }
        int ans = 0; // @23
        for (int i = m - 1; i < n; ++i) { // @24
            ans = max(ans, dp[i]); // @25
        }
        return ans; // @27
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=2 && int(a.size())<=20,"数据尺寸无效。");
for(int x:a) in.range(x,1,1000000000);
int m=in.range(in.num(),2,20);
in.check(m<=int(a.size())&&set<int>(a.begin(),a.end()).size()==a.size(),"球数过多或位置重复。");
return s.maxDistance(a,m);
