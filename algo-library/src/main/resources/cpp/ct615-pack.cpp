class Solution {
public:
    int findMaxForm(const vector<string>& strs, int m, int n) { // @5
        int length = int(strs.size()); // @6
        vector<int> zeros(length); // @7
        vector<int> ones(length); // @8
        for (int i = 0; i < length; ++i) { // @9
            const string& w = strs[i]; // @10
            for (int j = 0; j < int(w.size()); ++j) { // @11
                if (w[j] == '0') { // @12
                    ++zeros[i]; // @13
                } else { // @14
                    ++ones[i]; // @15
                }
            }
        }
        vector<vector<int>> dp(m + 1, vector<int>(n + 1)); // @19
        for (int i = 0; i < length; ++i) { // @20
            int z = zeros[i]; // @21
            int o = ones[i]; // @22
            for (int a = m; a >= z; --a) { // @23
                for (int b = n; b >= o; --b) { // @24
                    dp[a][b] = max(dp[a][b], 1 + dp[a - z][b - o]); // @25
                }
            }
        }
        return dp[m][n]; // @29
    }
};
%%
auto a=in.words(); in.range(int(a.size()),1,9);
for(const auto& w:a) { in.range(int(w.size()),1,10); for(char ch:w) in.check(string("01").find(ch)!=string::npos,"请检查单词字符。"); }
int b=in.range(in.num(),1,15);
int c=in.range(in.num(),1,15);
return s.findMaxForm(a, b, c);
