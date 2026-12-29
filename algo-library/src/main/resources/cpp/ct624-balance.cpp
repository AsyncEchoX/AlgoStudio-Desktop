class Solution {
public:
    int pivotIndex(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int diff = 0; // @7
        for (int i = 0; i < n - 1; ++i) { // @8
            diff += nums[i]; // @9
        }
        int ans = -1; // @11
        for (int i = n - 1; i >= 0; --i) { // @12
            if (diff == 0) { // @13
                ans = i; // @14
            }
            if (i > 0) { // @16
                diff -= nums[i] + nums[i - 1]; // @17
            }
        }
        return ans; // @20
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,60);
for(int z:a) in.range(z,-10000,10000);
return s.pivotIndex(a);
