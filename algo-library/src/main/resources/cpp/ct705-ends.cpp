class Solution {
public:
    int maxRepeating(const string& sequence, const string& word) { // @5
        int n = int(sequence.size()); // @6
        int m = int(word.size()); // @7
        int best = 0; // @8
        vector<int> dp(n + 1); // @9
        for (int i = m; i <= n; ++i) { // @10
            bool hit = sequence.compare(i - m, m, word) == 0; // @11
            if (hit) { // @12
                dp[i] = dp[i - m] + 1; // @13
                best = max(best, dp[i]); // @14
            }
        }
        return best; // @17
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,48);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
auto b=in.line(); in.range(int(b.size()),1,16);
for(char ch:b) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
return s.maxRepeating(a, b);
