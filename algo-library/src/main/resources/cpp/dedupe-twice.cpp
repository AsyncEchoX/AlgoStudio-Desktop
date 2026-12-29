class Solution {
public:
    int removeDuplicates(vector<int>& nums) { // @5
        int write = 0; // @6
        for (int read = 0; read < int(nums.size()); ++read) { // @7
            if (write < 2 || nums[read] != nums[write - 2]) { // @8
                nums[write] = nums[read]; // @9
                write += 1; // @10
            }
        }
        return write; // @13
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(-100000 <= item && item <= 100000, "nums 每个值应在 -100000 至 100000 之间。"s);
}
for (int z = 1; z < int(nums.size()); ++z) {
    in.check(nums[z - 1] <= nums[z], "输入需要非递减。"s);
}
int size=s.removeDuplicates(nums);
return vector<int>(nums.begin(),nums.begin()+size);
