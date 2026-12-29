class Solution {
public:
    int search(vector<int>& nums, int target) { // @5
        int total = 0; // @6
        for (int x : nums) { // @7
            if (x > target) { // @8
                break; // @9
            }
            if (x == target) { // @11
                total += 1; // @12
            }
        }
        return total; // @15
    }
};
%%
auto nums = in.ints();
auto target = in.num();
in.check(int(nums.size()) <= 80, "数组最多 80 项。"s);
for (int z = 1; z < int(nums.size()); ++z) {
    in.check(nums[z - 1] <= nums[z], "输入需要非递减。"s);
}
return s.search(nums, target);
