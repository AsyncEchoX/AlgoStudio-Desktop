class Solution {
public:
    int atMostNGivenDigitSet(vector<int>& digits, int n) { // @5
        string text = to_string(n); // @6
        int size = int(text.size()); // @7
        vector<int> ways = vector<int>(size); // @8
        ways[0] = 1; // @9
        int total = 0; // @10
        for (int i = 1; i < size; ++i) { // @11
            ways[i] = ways[i - 1] * int(digits.size()); // @12
            total += ways[i]; // @13
        }
        for (int i = 0; i < size; ++i) { // @15
            int limit = (text[i] - '0'); // @16
            bool matched = false; // @17
            for (int x : digits) { // @18
                if (x < limit) { // @19
                    total += ways[size - i - 1]; // @20
                }
                if (x == limit) { // @22
                    matched = true; // @23
                }
            }
            if (!matched) { // @26
                return total; // @27
            }
        }
        return total + 1; // @30
    }
};
%%
auto digits = in.ints();
auto n = in.num();
in.check(1 <= int(digits.size()) && int(digits.size()) <= 9, "digits 长度应在 1 到 9 之间。"s);
for (int item : digits) {
    in.check(1 <= item && item <= 9, "digits 每个值应在 1 至 9 之间。"s);
}
for (int z = 1; z < int(digits.size()); ++z) {
    in.check(digits[z - 1] < digits[z], "输入需要严格递增。"s);
}
in.check(1 <= n && n <= 1000000000, "n 取值为 1 至 1000000000。"s);
return s.atMostNGivenDigitSet(digits, n);
