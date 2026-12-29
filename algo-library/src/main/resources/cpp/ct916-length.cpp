class Solution {
public:
    int minSubarray(const vector<int>& nums, int p) { // @5
        int n = int(nums.size()); // @6
        long long sum = 0; // @7
        for (int i = 0; i < n; ++i) { // @8
            sum += nums[i]; // @9
        }
        if (sum % p == 0) { // @11
            return 0; // @12
        }
        for (int width = 1; width < n; ++width) { // @14
            long long removed = 0; // @15
            for (int i = 0; i < width; ++i) { // @16
                removed += nums[i]; // @17
            }
            for (int left = 0; left <= n - width; ++left) { // @19
                if (left > 0) { // @20
                    removed += nums[left + width - 1] - nums[left - 1]; // @21
                }
                if ((sum - removed) % p == 0) { // @23
                    return width; // @24
                }
            }
        }
        return -1; // @28
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,1,1000000000);
int b=in.range(in.num(),1,1000000000);
return s.minSubarray(a, b);
