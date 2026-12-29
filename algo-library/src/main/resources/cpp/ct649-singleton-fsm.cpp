class Solution {
public:
    int singleNumber(vector<int>& nums) { // @5
        int ones = 0; // @6
        int twos = 0; // @7
        for (int x : nums) { // @8
            ones = (ones ^ x) & ~twos; // @9
            twos = (twos ^ x) & ~ones; // @10
        }
        return ones; // @12
    }
};
%%
auto nums = in.ints();
in.check(1 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 1 到 64 之间。"s);
for (int item : nums) {
    in.check(-2147483648LL <= item && item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。"s);
}
unordered_map<int, int> counts = unordered_map<int, int>();
for (int num : nums) {
    counts[num] = (counts.contains(num) ? counts.at(num) : 0) + 1;
}
int one = 0;
for (int num : nums) {
    in.check(counts[num] == 1 || counts[num] == 3, "只允许出现一次或三次。"s);
    if (counts[num] == 1) {
        one += 1;
    }
}
in.check(one == 1, "需要恰好一个数字只出现一次。"s);
return s.singleNumber(nums);
