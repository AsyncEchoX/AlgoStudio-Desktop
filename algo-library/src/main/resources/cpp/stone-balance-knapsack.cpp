class Solution {
public:
    int lastStoneWeightII(vector<int>& stones) { // @5
        int total = 0; // @6
        for (int weight : stones) { // @7
            total += weight; // @8
        }
        int target = total / 2; // @10
        vector<int> dp = vector<int>(target + 1); // @11
        for (int weight : stones) { // @12
            for (int cap = target; cap > weight - 1; --cap) { // @13
                dp[cap] = std::max(dp[cap], dp[cap - weight] + weight); // @14
            }
        }
        return total - 2 * dp[target]; // @17
    }
};
%%
auto stones = in.ints();
in.check(1 <= int(stones.size()) && int(stones.size()) <= 20, "stones 长度应在 1 到 20 之间。"s);
for (int item : stones) {
    in.check(1 <= item && item <= 100, "stones 每个值应在 1 至 100 之间。"s);
}
int sumIn = 0;
for (int xIn : stones) {
    sumIn += xIn;
}
in.check(sumIn <= 400, "演示的总重量不能超过 400。"s);
return s.lastStoneWeightII(stones);
