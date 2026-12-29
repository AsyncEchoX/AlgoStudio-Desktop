class Solution {
public:
    int missingNumber(vector<int>& nums) { // @5
        int left = 0; // @6
        int right = int(nums.size()); // @7
        while (left < right) { // @8
            int mid = left + (right - left) / 2; // @9
            if (nums[mid] == mid) { // @10
                left = mid + 1; // @11
            } else { // @12
                right = mid; // @13
            }
        }
        return left; // @16
    }
};
%%
auto a = in.ints();
in.check(int(a.size()) <= 80, "最多输入 80 个数。");
for (int i = 0; i < int(a.size()); ++i) {
    in.range(a[i], 0, int(a.size()));
    in.check(i == 0 || a[i - 1] < a[i], "编号应严格递增。");
}
return s.missingNumber(a);
