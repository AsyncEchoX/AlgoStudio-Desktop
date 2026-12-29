class Solution {
public:
    int countPalindromicSubsequences(const string& s) { // @5
        int n = int(s.size()); // @6
        int mod = 1000000007; // @7
        vector<vector<int>> dp(n, vector<int>(n)); // @8
        for (int i = n - 1; i >= 0; --i) { // @9
            vector<int> first(4); // @10
            vector<int> last(4); // @11
            for (int j = i; j < n; ++j) { // @12
                int x = s[j] - 'a'; // @13
                if (first[x] == 0) { // @14
                    first[x] = j + 1; // @15
                }
                last[x] = j + 1; // @17
                for (int k = 0; k < 4; ++k) { // @18
                    if (first[k] > 0) { // @19
                        int add = 1; // @20
                        if (first[k] < last[k]) { // @21
                            add += 1 + dp[first[k]][last[k] - 2]; // @22
                        }
                        dp[i][j] = (dp[i][j] + add) % mod; // @24
                    }
                }
            }
        }
        return dp[0][n - 1]; // @29
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,96);
for(char ch:a) in.check(string("abcd").find(ch)!=string::npos,"请检查字符串字符。");
return s.countPalindromicSubsequences(a);
