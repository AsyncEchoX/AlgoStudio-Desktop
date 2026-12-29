class Solution {
public:
    int missingElement(const vector<int>& nums, int k) { // @5
        int n = int(nums.size()); // @6
        int remaining = k; // @7
        for (int i = 1; i < n; ++i) { // @8
            int gap = nums[i] - nums[i - 1] - 1; // @9
            if (remaining <= gap) { // @10
                return nums[i - 1] + remaining; // @11
            }
            remaining -= gap; // @13
        }
        return nums[n - 1] + remaining; // @15
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,50);
for(int z:a) in.range(z,1,1000000000);
int b=in.range(in.num(),1,1000000000);
for(int i=1;i<int(a.size());++i) in.check(a[i]>a[i-1],"需要严格递增数组。");
return s.missingElement(a, b);
