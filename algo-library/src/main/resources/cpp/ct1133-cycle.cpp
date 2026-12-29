class Solution {
public:
    int findRotateSteps(const string& ring, const string& key) { // @5
        int n = int(ring.size()); // @6
        int m = int(key.size()); // @7
        int inf = 1000000; // @8
        vector<int> dp(n); // @9
        for (int i = 1; i < n; ++i) { // @10
            dp[i] = inf; // @11
        }
        for (int k = 0; k < m; ++k) { // @13
            int rounds = 2 * n; // @14
            for (int step = 0; step < rounds; ++step) { // @15
                int j = step % n; // @16
                int prev = (j + n - 1) % n; // @17
                dp[j] = min(dp[j], dp[prev] + 1); // @18
            }
            for (int step = 0; step < rounds; ++step) { // @20
                int j = n - 1 - step % n; // @21
                int prev = (j + 1) % n; // @22
                dp[j] = min(dp[j], dp[prev] + 1); // @23
            }
            for (int j = 0; j < n; ++j) { // @25
                if (ring[j] == key[k]) { // @26
                    ++dp[j]; // @27
                } else { // @28
                    dp[j] = inf; // @29
                }
            }
        }
        int ans = inf; // @33
        for (int i = 0; i < n; ++i) { // @34
            ans = min(ans, dp[i]); // @35
        }
        return ans; // @37
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,20);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
auto b=in.line(); in.range(int(b.size()),1,20);
for(char ch:b) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
for(char x:b) in.check(a.find(x)!=string::npos,"目标字母必须在环上。");
return s.findRotateSteps(a, b);
