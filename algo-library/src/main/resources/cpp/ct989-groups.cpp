class Solution {
public:
    int minimumIncompatibility(const vector<int>& nums, int k) { // @5
        int n = int(nums.size()); // @6
        int width = n / k; // @7
        int size = 1 << n; // @8
        int full = size - 1; // @9
        vector<int> cost(size); // @10
        vector<int> dp(size); // @11
        for (int mask = 1; mask < size; ++mask) { // @12
            dp[mask] = 1000; // @13
            cost[mask] = -1; // @14
            int count = __builtin_popcount(mask); // @15
            if (count == width) { // @16
                int seen = 0; // @17
                int lo = n; // @18
                int hi = 1; // @19
                for (int i = 0; i < n; ++i) { // @20
                    if ((mask & (1 << i)) != 0) { // @21
                        seen |= 1 << nums[i]; // @22
                        lo = min(lo, nums[i]); // @23
                        hi = max(hi, nums[i]); // @24
                    }
                }
                int unique = __builtin_popcount(seen); // @27
                if (unique == width) { // @28
                    cost[mask] = hi - lo; // @29
                }
            }
        }
        for (int mask = 0; mask < full; ++mask) { // @33
            if (dp[mask] < 1000) { // @34
                int rest = full ^ mask; // @35
                int first = rest & -rest; // @36
                int sub = rest; // @37
                while (sub > 0) { // @38
                    if ((sub & first) != 0 && cost[sub] >= 0) { // @39
                        int next = mask | sub; // @40
                        dp[next] = min(dp[next], dp[mask] + cost[sub]); // @41
                    }
                    sub = (sub - 1) & rest; // @43
                }
            }
        }
        int ans = dp[full]; // @47
        if (ans == 1000) { // @48
            return -1; // @49
        }
        return ans; // @51
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,10);
for(int z:a) in.range(z,1,10);
int b=in.range(in.num(),1,10);
in.check(a.size()%b==0,"分组必须等大。"); for(int x:a) in.range(x,1,int(a.size()));
return s.minimumIncompatibility(a, b);
