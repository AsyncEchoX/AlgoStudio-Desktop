class Solution {
public:
    int smallestRangeII(const vector<int>& nums, int k) { // @5
        int n = int(nums.size()); // @6
        int best = 30000; // @7
        for (int mask = 0; mask < (1 << n); ++mask) { // @8
            int low = 20000; // @9
            int high = -10000; // @10
            for (int i = 0; i < n; ++i) { // @11
                int v = nums[i] - k; // @12
                if ((mask & (1 << i)) != 0) { // @13
                    v = nums[i] + k; // @14
                }
                low = min(low, v); // @16
                high = max(high, v); // @17
            }
            best = min(best, high - low); // @19
        }
        return best; // @21
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,10);
for(int z:a) in.range(z,0,10000);
int b=in.range(in.num(),0,10000);
return s.smallestRangeII(a, b);
