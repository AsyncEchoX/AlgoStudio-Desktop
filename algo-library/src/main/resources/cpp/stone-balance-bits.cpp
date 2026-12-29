class Solution {
public:
    int lastStoneWeightII(vector<int>& stones) { // @5
        int total = 0; // @6
        for (int weight : stones) { // @7
            total += weight; // @8
        }
        int target = total / 2; // @10
        int blocks = target / 30 + 1; // @11
        vector<long long> bits = vector<long long>(blocks); // @12
        bits[0] = 1LL; // @13
        int mask = 1073741823; // @14
        for (int weight : stones) { // @15
            int whole = weight / 30; // @16
            int shift = weight % 30; // @17
            for (int pos = blocks - 1; pos > whole - 1; --pos) { // @18
                int src = pos - whole; // @19
                long long moved = bits[src] << shift & mask; // @20
                if (shift > 0 && src > 0) { // @21
                    moved = moved | bits[src - 1] >> 30 - shift; // @22
                }
                bits[pos] = bits[pos] | moved; // @24
            }
        }
        int best = target; // @27
        while ((bits[best / 30] >> best % 30 & 1) == 0) { // @28
            best -= 1; // @29
        }
        return total - 2 * best; // @31
    }
};
%%
auto stones = in.ints();
in.check(1 <= int(stones.size()) && int(stones.size()) <= 20, "stones 长度应在 1 到 20 之间。"s);
for (int item : stones) {
    in.check(1 <= item && item <= 100, "stones 每个值应在 1 至 100 之间。"s);
}
int sumIn = 0;
for (int xIn : stones) {
    sumIn += xIn;
}
in.check(sumIn <= 400, "演示的总重量不能超过 400。"s);
return s.lastStoneWeightII(stones);
