class Solution {
public:
    int findMaximumXOR(vector<int>& nums) { // @5
        unordered_map<int, int> zero = unordered_map<int, int>(); // @6
        unordered_map<int, int> one = unordered_map<int, int>(); // @7
        int count = 1; // @8
        int best = 0; // @9
        int highest = 0; // @10
        for (int value : nums) { // @11
            while (highest < 30 && value >> highest + 1 != 0) { // @12
                highest += 1; // @13
            }
        }
        for (int value : nums) { // @16
            int node = 0; // @17
            int result = 0; // @18
            if (count > 1) { // @19
                for (int bit = highest; bit > -1; --bit) { // @20
                    int digit = value >> bit & 1; // @21
                    int opposite = digit == 0 ? (one.contains(node) ? one.at(node) : -1) : (zero.contains(node) ? zero.at(node) : -1); // @22
                    if (opposite >= 0) { // @23
                        node = opposite; // @24
                        result = result | 1 << bit; // @25
                    } else { // @26
                        node = digit == 0 ? zero[node] : one[node]; // @27
                    }
                }
                best = std::max(best, result); // @30
            }
            node = 0; // @32
            for (int bit = highest; bit > -1; --bit) { // @33
                int digit = value >> bit & 1; // @34
                if (digit == 0) { // @35
                    if (!zero.contains(node)) { // @36
                        zero[node] = count; // @37
                        count += 1; // @38
                    }
                    node = zero[node]; // @40
                } else { // @41
                    if (!one.contains(node)) { // @42
                        one[node] = count; // @43
                        count += 1; // @44
                    }
                    node = one[node]; // @46
                }
            }
        }
        return best; // @50
    }
};
%%
auto nums = in.ints();
in.check(1 <= int(nums.size()) && int(nums.size()) <= 16, "nums 长度应在 1 到 16 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 2147483647, "nums 每个值应在 0 至 2147483647 之间。"s);
}
return s.findMaximumXOR(nums);
