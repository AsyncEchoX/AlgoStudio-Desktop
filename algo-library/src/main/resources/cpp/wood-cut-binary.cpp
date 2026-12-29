class Solution {
public:
    int woodCut(vector<int>& wood, int k) { // @5
        int low = 1; // @6
        int high = 0; // @7
        for (int length : wood) { // @8
            high = std::max(high, length + 1); // @9
        }
        while (low < high) { // @11
            int mid = low + (high - low) / 2; // @12
            long long pieces = 0LL; // @13
            for (int length : wood) { // @14
                pieces += length / mid; // @15
                if (pieces >= k) { // @16
                    break; // @17
                }
            }
            if (pieces >= k) { // @20
                low = mid + 1; // @21
            } else { // @22
                high = mid; // @23
            }
        }
        return low - 1; // @26
    }
};
%%
auto wood = in.ints();
auto k = in.num();
in.check(1 <= int(wood.size()) && int(wood.size()) <= 24, "wood 长度应在 1 到 24 之间。"s);
for (int item : wood) {
    in.check(1 <= item && item <= 1000000000, "wood 每个值应在 1 至 1000000000 之间。"s);
}
in.check(1 <= k && k <= 100, "k 取值为 1 至 100。"s);
return s.woodCut(wood, k);
