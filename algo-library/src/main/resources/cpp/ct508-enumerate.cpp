class Solution {
public:
    int numSubarrayProductLessThanK(vector<int>& nums, int k) { // @5
        int total = 0; // @6
        for (int left = 0; left < int(nums.size()); ++left) { // @7
            long long product = 1; // @8
            for (int right = left; right < int(nums.size()); ++right) { // @9
                product *= nums[right]; // @10
                if (product >= k) { // @11
                    break; // @12
                }
                ++total; // @14
            }
        }
        return total; // @17
    }
};
%%
auto nums = in.ints();
in.range(int(nums.size()), 1, 64);
for (int x : nums) in.range(x, 1, 1000);
return s.numSubarrayProductLessThanK(nums, in.range(in.num(), 0, 1000000));
