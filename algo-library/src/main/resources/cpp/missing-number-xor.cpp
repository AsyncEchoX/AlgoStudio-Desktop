class Solution {
public:
    int missingNumber(vector<int>& nums) { // @5
        int result = int(nums.size()); // @6
        for (int i = 0; i < int(nums.size()); ++i) { // @7
            result ^= i ^ nums[i]; // @8
        }
        return result; // @10
    }
};
%%
auto nums = in.ints();
in.check(int(nums.size()) <= 80, "长度不能超过 80。"s);
unordered_set<int> seenIn = unordered_set<int>();
for (int vIn : nums) {
    in.check((0 <= vIn && vIn <= int(nums.size())) && !seenIn.contains(vIn), "请输入 0 到 n 中不重复的数字。"s);
    seenIn.insert(vIn);
}
return s.missingNumber(nums);
