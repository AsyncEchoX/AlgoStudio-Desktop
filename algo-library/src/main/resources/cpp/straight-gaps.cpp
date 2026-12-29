class Solution {
public:
    bool isStraight(vector<int>& cards) { // @5
        sort(cards.begin(), cards.end()); // @6
        int jokers = 0; // @7
        while (jokers < int(cards.size()) && cards[jokers] == 0) { // @8
            jokers += 1; // @9
        }
        int start = jokers + 1; // @11
        for (int i = start; i < int(cards.size()); ++i) { // @12
            int gap = cards[i] - cards[i - 1] - 1; // @13
            if (gap < 0) { // @14
                return false; // @15
            }
            jokers -= gap; // @17
            if (jokers < 0) { // @18
                return false; // @19
            }
        }
        return true; // @22
    }
};
%%
auto cards = in.ints();
in.check(5 <= int(cards.size()) && int(cards.size()) <= 5, "cards 长度应在 5 到 5 之间。"s);
for (int item : cards) {
    in.check(0 <= item && item <= 13, "cards 每个值应在 0 至 13 之间。"s);
}
int jokers = 0;
for (int x : cards) {
    if (x == 0) {
        jokers += 1;
    }
}
in.check(jokers <= 2, "一副牌最多有两张王。"s);
return s.isStraight(cards);
