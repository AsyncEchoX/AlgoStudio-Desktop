class Solution {
public:
    int atMostNGivenDigitSet(vector<int>& digits, int n) { // @5
        string text = to_string(n); // @6
        int smaller = 0; // @7
        bool equal = true; // @8
        for (int i = 0; i < int(text.size()); ++i) { // @9
            int limit = (text[i] - '0'); // @10
            smaller *= int(digits.size()); // @11
            if (i > 0) { // @12
                smaller += int(digits.size()); // @13
            }
            if (equal) { // @15
                equal = false; // @16
                for (int x : digits) { // @17
                    if (x < limit) { // @18
                        smaller += 1; // @19
                    }
                    if (x == limit) { // @21
                        equal = true; // @22
                    }
                }
            }
        }
        return equal ? smaller + 1 : smaller; // @27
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
