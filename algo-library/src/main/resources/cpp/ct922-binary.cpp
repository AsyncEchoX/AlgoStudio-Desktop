class Solution {
public:
    int fixedPoint(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int lo = 0; // @7
        int hi = n; // @8
        while (lo < hi) { // @9
            int mid = lo + (hi - lo) / 2; // @10
            if (nums[mid] < mid) { // @11
                lo = mid + 1; // @12
            }
            else { // @14
                hi = mid; // @15
            }
        }
        if (lo < n && nums[lo] == lo) { // @18
            return lo; // @19
        }
        return -1; // @21
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=48,"数据尺寸无效。");
for(int x:a) in.range(x,-2147483648,2147483647);
for(int i=1;i<int(a.size());i++)in.check(a[i]>a[i-1],"需要严格递增。");
return s.fixedPoint(a);
