class Solution {
public:
    int longestStrChain(const vector<string>& words) { // @5
        int n = int(words.size()); // @6
        vector<string> order = words; // @7
        stable_sort(order.begin(), order.end(), [](const string& a, const string& b) { return a.size() < b.size(); }); // @8
        int best = 1; // @9
        vector<int> dp(n); // @10
        for (int i = 0; i < n; ++i) { // @11
            const string& w = order[i]; // @12
            dp[i] = 1; // @13
            for (int j = 0; j < i; ++j) { // @14
                const string& a = order[j]; // @15
                if (int(a.size()) + 1 == int(w.size())) { // @16
                    int p = 0; // @17
                    for (int k = 0; k < int(w.size()); ++k) { // @18
                        if (p < int(a.size()) && a[p] == w[k]) { // @19
                            ++p; // @20
                        }
                    }
                    if (p == int(a.size())) { // @23
                        dp[i] = max(dp[i], dp[j] + 1); // @24
                    }
                }
            }
            best = max(best, dp[i]); // @28
        }
        return best; // @30
    }
};
%%
auto a=in.words(); in.range(int(a.size()),1,18);
for(const auto& w:a) { in.range(int(w.size()),1,12); for(char ch:w) in.check(ch>='a' && ch<='z',"请检查单词字符。"); }
return s.longestStrChain(a);
