class Solution {
public:
    bool stoneGame(vector<int>& piles) { // @5
        int even = 0; // @6
        int odd = 0; // @7
        for (int i = 0; i < int(piles.size()); i += 2) { // @8
            even += piles[i]; // @9
            odd += piles[i + 1]; // @10
        }
        int guaranteed = std::max(even, odd); // @12
        return guaranteed > std::min(even, odd); // @13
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
