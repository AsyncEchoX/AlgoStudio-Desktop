class Solution {
public:
    int missingElement(const vector<int>& nums, int k) { // @5
        int n = int(nums.size()); // @6
        int left = 0; // @7
        int right = n; // @8
        while (left < right) { // @9
            int mid = left + (right - left) / 2; // @10
            int missing = nums[mid] - nums[0] - mid; // @11
            if (missing < k) { // @12
                left = mid + 1; // @13
            } else { // @14
                right = mid; // @15
            }
        }
        int prev = left - 1; // @18
        int used = nums[prev] - nums[0] - prev; // @19
        return nums[prev] + (k - used); // @20
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,50);
for(int z:a) in.range(z,1,1000000000);
int b=in.range(in.num(),1,1000000000);
for(int i=1;i<int(a.size());++i) in.check(a[i]>a[i-1],"需要严格递增数组。");
return s.missingElement(a, b);
