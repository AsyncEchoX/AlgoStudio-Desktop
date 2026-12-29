class Solution {
public:
    int numDecodings(const string& digits) { // @5
        vector<int> memo = vector<int>(int(digits.size())); // @6
        fill(memo.begin(), memo.end(), -1); // @7
        int ways = solveFrom(digits, 0, memo); // @8
        return ways; // @9
    }

    int solveFrom(const string& digits, int pos, vector<int>& memo) { // @12
        if (pos == int(digits.size())) { // @13
            return 1; // @14
        }
        if (digits[pos] == '0') { // @16
            return 0; // @17
        }
        if (memo[pos] >= 0) { // @19
            return memo[pos]; // @20
        }
        int total = solveFrom(digits, pos + 1, memo); // @22
        if (pos + 1 < int(digits.size()) && (digits[pos] - '0') * 10 + (digits[pos + 1] - '0') <= 26) { // @23
            total += solveFrom(digits, pos + 2, memo); // @24
        }
        memo[pos] = total; // @26
        return total; // @27
    }
};
%%
auto digits = in.line();
in.check(1 <= int(digits.size()) && int(digits.size()) <= 44, "digits 长度应在 1 到 44 之间。"s);
for (char symbol : digits) {
    in.check("0123456789"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.numDecodings(digits);
