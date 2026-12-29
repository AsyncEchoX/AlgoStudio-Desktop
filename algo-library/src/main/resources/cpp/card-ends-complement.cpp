class Solution {
public:
    int maxScore(vector<int>& cards, int k) { // @5
        int width = int(cards.size()) - k; // @6
        int total = 0; // @7
        int window = 0; // @8
        int minimum = 0; // @9
        for (int i = 0; i < int(cards.size()); ++i) { // @10
            total += cards[i]; // @11
            window += cards[i]; // @12
            if (i >= width) { // @13
                window -= cards[i - width]; // @14
            }
            if (i + 1 == width) { // @16
                minimum = window; // @17
            }
            if (i + 1 > width) { // @19
                minimum = std::min(minimum, window); // @20
            }
        }
        return total - minimum; // @23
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
