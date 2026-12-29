class Solution {
public:
    int mergeStones(const vector<int>& stones, int k) { // @5
        int n = int(stones.size()); // @6
        if ((n - 1) % (k - 1) != 0) { // @7
            return -1; // @8
        }
        vector<int> prefix(n + 1); // @10
        for (int i = 0; i < n; ++i) { // @11
            prefix[i + 1] = prefix[i] + stones[i]; // @12
        }
        int full = (1 << (n - 1)) - 1; // @14
        vector<int> dp(full + 1); // @15
        fill(dp.begin(),dp.end(),1000000); // @16
        dp[full] = 0; // @17
        for (int mask = full; mask > 0; --mask) { // @18
            if (dp[mask] == 1000000) { // @19
                continue; // @20
            }
            vector<int> pos(n + 1); // @22
            int size = 0; // @23
            for (int p = 1; p <= n; ++p) { // @24
                if (p == n || (mask & (1 << (p - 1))) != 0) { // @25
                    ++size; // @26
                    pos[size] = p; // @27
                }
            }
            for (int i = 0; i + k <= size; ++i) { // @30
                int l = pos[i], r = pos[i + k]; // @31
                int next = mask & ~((1 << (r - 1)) - (1 << l)); // @32
                int cost = dp[mask] + prefix[r] - prefix[l]; // @33
                dp[next] = min(dp[next], cost); // @34
            }
        }
        return dp[0]; // @37
    }
};
%%
auto a=in.ints();
in.range(int(a.size()),1,9);
for(int x:a) in.range(x,1,100);
return s.mergeStones(a,in.range(in.num(),2,9));
