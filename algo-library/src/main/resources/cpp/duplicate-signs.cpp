class Solution {
public:
    vector<int> findDuplicates(vector<int>& nums) { // @5
        vector<int> ans = vector<int>(); // @6
        for (int i = 0; i < int(nums.size()); ++i) { // @7
            int value = std::abs(nums[i]); // @8
            int pos = value - 1; // @9
            if (nums[pos] < 0) { // @10
                ans.push_back(value); // @11
            } else { // @12
                nums[pos] = -nums[pos]; // @13
            }
        }
        for (int i = 0; i < int(nums.size()); ++i) { // @16
            nums[i] = std::abs(nums[i]); // @17
        }
        return ans; // @19
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(1 <= item && item <= 64, "nums 每个值应在 1 至 64 之间。"s);
}
vector<int> freq = vector<int>(int(nums.size()) + 1);
for (int x : nums) {
    in.check(x <= int(nums.size()), "数值不能超过数组长度。"s);
    freq[x] += 1;
    in.check(freq[x] <= 2, "每个值最多出现两次。"s);
}
return s.findDuplicates(nums);
