class Solution {
public:
    int numTrees(int n) { // @5
        vector<int> dp = vector<int>(n + 1); // @6
        dp[0] = 1; // @7
        for (int size = 1; size < n + 1; ++size) { // @8
            for (int left = 0; left < size; ++left) { // @9
                int right = size - left - 1; // @10
                dp[size] += dp[left] * dp[right]; // @11
            }
        }
        return dp[n]; // @14
    }
};
%%
auto n = in.num();
in.check(0 <= n && n <= 19, "n 取值为 0 至 19。"s);
return s.numTrees(n);
