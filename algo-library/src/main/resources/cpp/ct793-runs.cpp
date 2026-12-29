class Solution {
public:
    int numberOfArithmeticSlices(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int total = 0; // @7
        int i = 1; // @8
        while (i < n) { // @9
            int start = i; // @10
            int diff = nums[i] - nums[i - 1]; // @11
            while (i < n && nums[i] - nums[i - 1] == diff) { // @12
                ++i; // @13
            }
            int count = i - start; // @15
            total += count * (count - 1) / 2; // @16
        }
        return total; // @18
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,-1000,1000);
return s.numberOfArithmeticSlices(a);
