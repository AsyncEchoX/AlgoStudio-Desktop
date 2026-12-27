class Solution {
public:
    int maxValue(const vector<int>& weight, const vector<int>& value, int cap) { // @5
        vector<int> dp(cap + 1, 0); // @6
        for (int i = 0; i < int(weight.size()); ++i) { // @7
            int w = weight[i], v = value[i]; // @8
            for (int c = w; c <= cap; ++c) { // @9
                int keep = dp[c]; // @10
                int take = dp[c - w] + v; // @11
                dp[c] = max(keep, take); // @12
            }
        }
        return dp[cap]; // @15
    }
};
%%
auto weight = in.ints();
auto value = in.ints();
int cap = in.range(in.num(), 0, 24);
in.check(weight.size() == value.size() && weight.size() <= 10, "重量和价值数组应等长，至多 10 项");
for (int w : weight) in.range(w, 1, 10000000);
for (int v : value) in.range(v, 0, 10000000);
return s.maxValue(weight, value, cap);
