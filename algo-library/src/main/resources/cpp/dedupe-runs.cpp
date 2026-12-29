class Solution {
public:
    int removeDuplicates(vector<int>& nums) { // @5
        int start = 0; // @6
        int write = 0; // @7
        while (start < int(nums.size())) { // @8
            int value = nums[start]; // @9
            int end = start + 1; // @10
            while (end < int(nums.size()) && nums[end] == value) { // @11
                end += 1; // @12
            }
            int keep = std::min(2, end - start); // @14
            for (int j = 0; j < keep; ++j) { // @15
                nums[write] = value; // @16
                write += 1; // @17
            }
            start = end; // @19
        }
        return write; // @21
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
