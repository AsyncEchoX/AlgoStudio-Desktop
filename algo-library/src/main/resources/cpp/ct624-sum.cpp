class Solution {
public:
    int pivotIndex(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int sum = 0; // @7
        for (int x : nums) { // @8
            sum += x; // @9
        }
        int left = 0; // @11
        for (int i = 0; i < n; ++i) { // @12
            int right = sum - left - nums[i]; // @13
            if (left == right) { // @14
                return i; // @15
            }
            left += nums[i]; // @17
        }
        return -1; // @19
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,60);
for(int z:a) in.range(z,-10000,10000);
return s.pivotIndex(a);
