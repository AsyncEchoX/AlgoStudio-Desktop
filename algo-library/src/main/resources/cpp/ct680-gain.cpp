class Solution {
public:
    int maxValueAfterReverse(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int original = 0; // @7
        if (n == 1) { // @8
            return 0; // @9
        }
        int low = -100000; // @11
        int high = 100000; // @12
        int gain = 0; // @13
        for (int i = 1; i < n; ++i) { // @14
            int a = nums[i - 1]; // @15
            int b = nums[i]; // @16
            int cost = abs(a - b); // @17
            original += cost; // @18
            gain = max(gain, abs(nums[0] - b) - cost); // @19
            gain = max(gain, abs(nums[n - 1] - a) - cost); // @20
            low = max(low, min(a, b)); // @21
            high = min(high, max(a, b)); // @22
        }
        gain = max(gain, 2 * (low - high)); // @24
        return original + gain; // @25
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,48);
for(int z:a) in.range(z,-100000,100000);
return s.maxValueAfterReverse(a);
