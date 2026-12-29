class Solution {
public:
    int intersectionSizeTwo(const vector<vector<int>>& intervals) { // @5
        int n = int(intervals.size()); // @6
        int cap = 0; // @7
        for (int i = 0; i < n; ++i) { // @8
            cap = max(cap, intervals[i][1] + 1); // @9
        }
        vector<int> dp(cap + 1); // @11
        bool changed = true; // @12
        while (changed) { // @13
            changed = false; // @14
            for (int i = 1; i <= cap; ++i) { // @15
                if (dp[i] < dp[i - 1]) { // @16
                    dp[i] = dp[i - 1]; // @17
                    changed = true; // @18
                }
            }
            for (int i = cap; i > 0; --i) { // @21
                if (dp[i - 1] < dp[i] - 1) { // @22
                    dp[i - 1] = dp[i] - 1; // @23
                    changed = true; // @24
                }
            }
            for (int i = 0; i < n; ++i) { // @27
                int a = intervals[i][0]; // @28
                int b = intervals[i][1] + 1; // @29
                if (dp[b] < dp[a] + 2) { // @30
                    dp[b] = dp[a] + 2; // @31
                    changed = true; // @32
                }
            }
        }
        return dp[cap]; // @36
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,24);
in.range(int(a[0].size()),2,2);
for(const auto& row:a) for(int v:row) in.range(v,0,80);
for(auto& row:a) in.check(row[0]<row[1],"左端点应小于右端点。"); return s.intersectionSizeTwo(a);
