class Solution {
public:
    int findPeakElement(const vector<int>& nums) { // @5
        int lo = 0, hi = int(nums.size()) - 1; // @6
        while (lo < hi) { // @7
            int mid = lo + (hi - lo) / 2; // @8
            if (nums[mid] < nums[mid + 1]) { // @9
                lo = mid + 1; // @10
            } else { // @11
                hi = mid; // @12
            }
        }
        return lo; // @15
    }
};
%%
auto a=in.ints();
in.check(!a.empty() && adjacent_find(a.begin(),a.end())==a.end(),"数组非空且相邻高度不同");
return s.findPeakElement(a);
