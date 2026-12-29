class Solution {
public:
    int superEggDrop(int k, int n) { // @5
        if (k == 1) { // @6
            return n; // @7
        }
        vector<int> dp = vector<int>(k + 1); // @9
        int moves = 0; // @10
        while (dp[k] < n) { // @11
            moves += 1; // @12
            for (int eggs = k; eggs > 0; --eggs) { // @13
                dp[eggs] = std::min(n, dp[eggs] + dp[eggs - 1] + 1); // @14
            }
        }
        return moves; // @17
    }
};
%%
auto k = in.num();
auto n = in.num();
in.check(1 <= k && k <= 20, "k 取值为 1 至 20。"s);
in.check(0 <= n && n <= 100000, "n 取值为 0 至 100000。"s);
return s.superEggDrop(k, n);
