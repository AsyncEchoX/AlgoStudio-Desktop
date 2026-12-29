class Solution {
public:
    int candy(vector<int>& ratings) { // @5
        int n = int(ratings.size()); // @6
        vector<int> amounts = vector<int>(n); // @7
        fill(amounts.begin(), amounts.end(), 1); // @8
        for (int i = 1; i < n; ++i) { // @9
            if (ratings[i] > ratings[i - 1]) { // @10
                amounts[i] = amounts[i - 1] + 1; // @11
            }
        }
        int total = 0; // @14
        for (int i = n - 1; i > -1; --i) { // @15
            if (i + 1 < n && ratings[i] > ratings[i + 1]) { // @16
                amounts[i] = std::max(amounts[i], amounts[i + 1] + 1); // @17
            }
            total += amounts[i]; // @19
        }
        return total; // @21
    }
};
%%
auto ratings = in.ints();
in.check(0 <= int(ratings.size()) && int(ratings.size()) <= 64, "ratings 长度应在 0 到 64 之间。"s);
for (int item : ratings) {
    in.check(0 <= item && item <= 10000, "ratings 每个值应在 0 至 10000 之间。"s);
}
return s.candy(ratings);
