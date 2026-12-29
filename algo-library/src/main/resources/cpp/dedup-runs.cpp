class Solution {
public:
    int removeDuplicates(vector<int>& nums) { // @5
        int write = 0; // @6
        int i = 0; // @7
        while (i < int(nums.size())) { // @8
            int value = nums[i]; // @9
            nums[write] = value; // @10
            write += 1; // @11
            while (i < int(nums.size()) && nums[i] == value) { // @12
                i += 1; // @13
            }
        }
        return write; // @16
    }
};
%%
auto nums = in.ints();
for (int z = 1; z < int(nums.size()); ++z) {
    in.check(nums[z - 1] <= nums[z], "输入需要非递减。"s);
}
int length=s.removeDuplicates(nums); nums.resize(length); return nums;
