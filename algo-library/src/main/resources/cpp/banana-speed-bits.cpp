class Solution {
public:
    int minEatingSpeed(vector<int>& piles, int h) { // @5
        int maximum = 0; // @6
        for (int size : piles) { // @7
            maximum = std::max(maximum, size); // @8
        }
        int bit = 1; // @10
        while (bit <= maximum / 2) { // @11
            bit *= 2; // @12
        }
        int slow = 0; // @14
        while (bit > 0) { // @15
            int trial = slow + bit; // @16
            int remaining = h; // @17
            for (int size : piles) { // @18
                remaining -= (size - 1) / trial + 1; // @19
                if (remaining < 0) { // @20
                    break; // @21
                }
            }
            if (remaining < 0) { // @24
                slow = trial; // @25
            }
            bit = bit / 2; // @27
        }
        return slow + 1; // @29
    }
};
%%
auto piles = in.ints();
auto h = in.num();
in.check(1 <= int(piles.size()) && int(piles.size()) <= 32, "piles 长度应在 1 到 32 之间。"s);
for (int item : piles) {
    in.check(1 <= item && item <= 1000000000, "piles 每个值应在 1 至 1000000000 之间。"s);
}
in.check(1 <= h && h <= 1000000000, "h 取值为 1 至 1000000000。"s);
in.check(int(piles.size()) <= h, "每堆至少要花一小时。"s);
return s.minEatingSpeed(piles, h);
