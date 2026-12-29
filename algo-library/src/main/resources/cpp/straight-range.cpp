class Solution {
public:
    bool isStraight(vector<int>& cards) { // @5
        unordered_set<int> seen = unordered_set<int>(); // @6
        int low = 14; // @7
        int high = 0; // @8
        for (int x : cards) { // @9
            if (x == 0) { // @10
                continue; // @11
            }
            if (seen.contains(x)) { // @13
                return false; // @14
            }
            seen.insert(x); // @16
            low = std::min(low, x); // @17
            high = std::max(high, x); // @18
        }
        return high - low < 5; // @20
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
