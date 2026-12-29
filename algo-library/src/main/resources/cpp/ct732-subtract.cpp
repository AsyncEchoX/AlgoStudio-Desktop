class Solution {
public:
    int numSubarrayBoundedMax(const vector<int>& nums, int left, int right) { // @5
        int n = int(nums.size()); // @6
        int total = 0; // @7
        int upper = 0; // @8
        int lower = 0; // @9
        for (int i = 0; i < n; ++i) { // @10
            if (nums[i] <= right) { // @11
                ++upper; // @12
            } else { // @13
                upper = 0; // @14
            }
            if (nums[i] < left) { // @16
                ++lower; // @17
            } else { // @18
                lower = 0; // @19
            }
            total += upper - lower; // @21
        }
        return total; // @23
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,0,1000000000);
int b=in.range(in.num(),0,1000000000);
int c=in.range(in.num(),0,1000000000);
in.check(b<=c,"下界不能超过上界。");
return s.numSubarrayBoundedMax(a, b, c);
