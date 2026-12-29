class Solution {
public:
    int numberOfArithmeticSlices(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int total = 0; // @7
        int ending = 0; // @8
        for (int i = 2; i < n; ++i) { // @9
            if (nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]) { // @10
                ++ending; // @11
            } else { // @12
                ending = 0; // @13
            }
            total += ending; // @15
        }
        return total; // @17
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,-1000,1000);
return s.numberOfArithmeticSlices(a);
