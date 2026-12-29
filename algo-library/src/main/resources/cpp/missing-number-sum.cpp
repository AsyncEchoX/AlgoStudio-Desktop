class Solution {
public:
    int missingNumber(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        long long total = static_cast<long long>(n) * (n + 1) / 2; // @7
        for (int x : nums) { // @8
            total -= x; // @9
        }
        return static_cast<int>(total); // @11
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
