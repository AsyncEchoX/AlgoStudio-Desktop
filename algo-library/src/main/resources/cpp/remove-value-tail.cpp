class Solution {
public:
    int removeElement(vector<int>& nums, int val) { // @5
        int left = 0; // @6
        int end = int(nums.size()); // @7
        while (left < end) { // @8
            if (nums[left] == val) { // @9
                end -= 1; // @10
                nums[left] = nums[end]; // @11
            } else { // @12
                left += 1; // @13
            }
        }
        return end; // @16
    }
};
%%
auto nums = in.ints();
auto val = in.num();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(-100000 <= item && item <= 100000, "nums 每个值应在 -100000 至 100000 之间。"s);
}
in.check(-100000 <= val && val <= 100000, "val 取值为 -100000 至 100000。"s);
int size=s.removeElement(nums, val);
return vector<int>(nums.begin(),nums.begin()+size);
