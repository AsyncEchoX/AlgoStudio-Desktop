class Solution {
public:
    bool stoneGame(vector<int>& piles) { // @5
        vector<int> dp = piles; // @6
        int n = int(piles.size()); // @7
        for (int size = 2; size < n + 1; ++size) { // @8
            for (int left = 0; left < n - size + 1; ++left) { // @9
                int right = left + size - 1; // @10
                int first = piles[left] - dp[left + 1]; // @11
                int last = piles[right] - dp[left]; // @12
                dp[left] = std::max(first, last); // @13
            }
        }
        return dp[0] > 0; // @16
    }
};
%%
auto piles = in.ints();
in.check(2 <= int(piles.size()) && int(piles.size()) <= 16, "piles 长度应在 2 到 16 之间。"s);
for (int item : piles) {
    in.check(1 <= item && item <= 100000, "piles 每个值应在 1 至 100000 之间。"s);
}
int sumIn = 0;
for (int valueIn : piles) {
    sumIn += valueIn;
}
in.check(int(piles.size()) % 2 == 0 && sumIn % 2 == 1, "堆数必须为偶数，石子总数必须为奇数。"s);
return s.stoneGame(piles);
