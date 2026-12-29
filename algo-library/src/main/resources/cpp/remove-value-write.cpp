class Solution {
public:
    int removeElement(vector<int>& nums, int val) { // @5
        int write = 0; // @6
        for (int read = 0; read < int(nums.size()); ++read) { // @7
            if (nums[read] != val) { // @8
                nums[write] = nums[read]; // @9
                write += 1; // @10
            }
        }
        return write; // @13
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
