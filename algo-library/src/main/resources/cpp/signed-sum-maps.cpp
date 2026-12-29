class Solution {
public:
    int findTargetSumWays(vector<int>& nums, int target) { // @5
        unordered_map<int, int> ways = unordered_map<int, int>(); // @6
        vector<int> sums = vector<int>(); // @7
        sums.push_back(0); // @8
        ways[0] = 1; // @9
        for (int x : nums) { // @10
            unordered_map<int, int> following = unordered_map<int, int>(); // @11
            vector<int> newSums = vector<int>(); // @12
            for (int value : sums) { // @13
                for (int sign = -1; sign < 2; sign += 2) { // @14
                    int nxt = value + sign * x; // @15
                    if (!following.contains(nxt)) { // @16
                        newSums.push_back(nxt); // @17
                        following[nxt] = 0; // @18
                    }
                    following[nxt] += ways[value]; // @20
                }
            }
            sums = newSums; // @23
            ways = following; // @24
        }
        return (ways.contains(target) ? ways.at(target) : 0); // @26
    }
};
%%
auto nums = in.ints();
auto target = in.num();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 15, "nums 长度应在 0 到 15 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 40, "nums 每个值应在 0 至 40 之间。"s);
}
in.check(-10000 <= target && target <= 10000, "target 取值为 -10000 至 10000。"s);
int sumIn = 0;
for (int vIn : nums) {
    sumIn += vIn;
}
in.check(sumIn <= 96, "数组元素之和不能超过 96。"s);
return s.findTargetSumWays(nums, target);
