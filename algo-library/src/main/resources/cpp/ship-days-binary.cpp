class Solution {
public:
    int shipWithinDays(vector<int>& weights, int days) { // @5
        int low = 0; // @6
        int high = 0; // @7
        for (int w : weights) { // @8
            low = std::max(low, w); // @9
            high += w; // @10
        }
        while (low < high) { // @12
            int capacity = low + (high - low) / 2; // @13
            int used = 1; // @14
            int load = 0; // @15
            for (int w : weights) { // @16
                if (load + w > capacity) { // @17
                    used += 1; // @18
                    load = 0; // @19
                }
                load += w; // @21
            }
            if (used <= days) { // @23
                high = capacity; // @24
            } else { // @25
                low = capacity + 1; // @26
            }
        }
        return low; // @29
    }
};
%%
auto weights = in.ints();
auto days = in.num();
in.check(1 <= int(weights.size()) && int(weights.size()) <= 12, "weights 长度应在 1 到 12 之间。"s);
for (int item : weights) {
    in.check(1 <= item && item <= 1000000, "weights 每个值应在 1 至 1000000 之间。"s);
}
in.check(1 <= days && days <= int(weights.size()), "天数应在 1 与包裹数量之间。"s);
return s.shipWithinDays(weights, days);
