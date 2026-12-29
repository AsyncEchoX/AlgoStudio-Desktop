class Solution {
public:
    int maxValueAfterReverse(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int original = 0; // @7
        for (int i = 1; i < n; ++i) { // @8
            original += abs(nums[i] - nums[i - 1]); // @9
        }
        int best = original; // @11
        for (int l = 0; l < n; ++l) { // @12
            for (int r = l; r < n; ++r) { // @13
                int value = original; // @14
                if (l > 0) { // @15
                    value += abs(nums[l - 1] - nums[r]) - abs(nums[l - 1] - nums[l]); // @16
                }
                if (r + 1 < n) { // @18
                    value += abs(nums[r + 1] - nums[l]) - abs(nums[r + 1] - nums[r]); // @19
                }
                best = max(best, value); // @21
            }
        }
        return best; // @24
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,48);
for(int z:a) in.range(z,-100000,100000);
return s.maxValueAfterReverse(a);
