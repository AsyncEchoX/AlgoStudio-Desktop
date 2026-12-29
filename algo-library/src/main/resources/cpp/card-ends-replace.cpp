class Solution {
public:
    int maxScore(vector<int>& cards, int k) { // @5
        int total = 0; // @6
        for (int i = 0; i < k; ++i) { // @7
            total += cards[i]; // @8
        }
        int best = total; // @10
        int n = int(cards.size()); // @11
        for (int count = 1; count < k + 1; ++count) { // @12
            total -= cards[k - count]; // @13
            total += cards[n - count]; // @14
            best = std::max(best, total); // @15
        }
        return best; // @17
    }
};
%%
auto cards = in.ints();
auto k = in.num();
in.check(1 <= int(cards.size()) && int(cards.size()) <= 60, "cards 长度应在 1 到 60 之间。"s);
for (int item : cards) {
    in.check(1 <= item && item <= 1000000, "cards 每个值应在 1 至 1000000 之间。"s);
}
in.check(0 <= k && k <= int(cards.size()), "取牌数量应在零至总张数之间。"s);
return s.maxScore(cards, k);
