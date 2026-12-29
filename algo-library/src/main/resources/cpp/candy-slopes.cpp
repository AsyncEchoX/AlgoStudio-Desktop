class Solution {
public:
    int candy(vector<int>& ratings) { // @5
        if (int(ratings.size()) == 0) { // @6
            return 0; // @7
        }
        int total = 1; // @9
        int up = 1; // @10
        int peak = 1; // @11
        int down = 0; // @12
        for (int i = 1; i < int(ratings.size()); ++i) { // @13
            if (ratings[i] >= ratings[i - 1]) { // @14
                up = ratings[i] > ratings[i - 1] ? up + 1 : 1; // @15
                peak = up; // @16
                down = 0; // @17
                total += up; // @18
            } else { // @19
                up = 1; // @20
                down += 1; // @21
                total += down; // @22
                if (down >= peak) { // @23
                    total += 1; // @24
                }
            }
        }
        return total; // @28
    }
};
%%
auto ratings = in.ints();
in.check(0 <= int(ratings.size()) && int(ratings.size()) <= 64, "ratings 长度应在 0 到 64 之间。"s);
for (int item : ratings) {
    in.check(0 <= item && item <= 10000, "ratings 每个值应在 0 至 10000 之间。"s);
}
return s.candy(ratings);
