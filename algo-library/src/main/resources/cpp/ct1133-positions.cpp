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
            vector<int> next(n); // @14
            for (int j = 0; j < n; ++j) { // @15
                next[j] = inf; // @16
                if (ring[j] == key[k]) { // @17
                    for (int i = 0; i < n; ++i) { // @18
                        int gap = abs(i - j); // @19
                        int dist = min(gap, n - gap); // @20
                        next[j] = min(next[j], dp[i] + dist + 1); // @21
                    }
                }
            }
            dp = next; // @25
        }
        int ans = inf; // @27
        for (int i = 0; i < n; ++i) { // @28
            ans = min(ans, dp[i]); // @29
        }
        return ans; // @31
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,20);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
auto b=in.line(); in.range(int(b.size()),1,20);
for(char ch:b) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
for(char x:b) in.check(a.find(x)!=string::npos,"目标字母必须在环上。");
return s.findRotateSteps(a, b);
