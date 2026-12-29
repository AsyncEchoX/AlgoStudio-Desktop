class Solution {
public:
    int missingNumber(vector<int>& nums) { // @5
        int gap = int(nums.size()); // @6
        for (int i = 0; i < int(nums.size()); ++i) { // @7
            gap ^= i; // @8
            gap ^= nums[i]; // @9
        }
        return gap; // @11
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
