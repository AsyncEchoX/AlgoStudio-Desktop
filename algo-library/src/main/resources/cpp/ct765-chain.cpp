class Solution {
public:
    int minDeletionSize(const vector<string>& strs) { // @5
        int m = int(strs.size()); // @6
        int n = int(strs[0].size()); // @7
        vector<int> dp(n); // @8
        int best = 0; // @9
        for (int j = 0; j < n; ++j) { // @10
            dp[j] = 1; // @11
            for (int i = 0; i < j; ++i) { // @12
                bool ok = true; // @13
                for (int r = 0; r < m; ++r) { // @14
                    const string& w = strs[r]; // @15
                    if (w[i] > w[j]) { // @16
                        ok = false; // @17
                        break; // @18
                    }
                }
                if (ok) { // @21
                    dp[j] = max(dp[j], dp[i] + 1); // @22
                }
            }
            best = max(best, dp[j]); // @25
        }
        return n - best; // @27
    }
};
%%
auto a=in.words(); in.range(int(a.size()),1,8);
for(const auto& w:a) { in.range(int(w.size()),1,9); for(char ch:w) in.check(ch>='a' && ch<='z',"请检查单词字符。"); }
for(const auto& w:a) in.check(w.size()==a[0].size(),"各行应等长。");
return s.minDeletionSize(a);
