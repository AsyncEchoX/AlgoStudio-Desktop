class Solution {
public:
    int minEatingSpeed(vector<int>& piles, int h) { // @5
        int low = 1; // @6
        int high = 1; // @7
        for (int size : piles) { // @8
            high = std::max(high, size); // @9
        }
        while (low < high) { // @11
            int mid = low + (high - low) / 2; // @12
            long long hours = 0LL; // @13
            for (int size : piles) { // @14
                hours += (size - 1) / mid + 1; // @15
            }
            if (hours <= h) { // @17
                high = mid; // @18
            } else { // @19
                low = mid + 1; // @20
            }
        }
        return low; // @23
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
