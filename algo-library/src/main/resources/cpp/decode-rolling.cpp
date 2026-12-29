class Solution {
public:
    int numDecodings(const string& digits) { // @5
        int older = 1; // @6
        int prev = digits[0] == '0' ? 0 : 1; // @7
        for (int i = 1; i < int(digits.size()); ++i) { // @8
            int ways = digits[i] != '0' ? prev : 0; // @9
            int pair = (digits[i - 1] - '0') * 10 + (digits[i] - '0'); // @10
            if (10 <= pair && pair <= 26) { // @11
                ways += older; // @12
            }
            older = prev; // @14
            prev = ways; // @15
        }
        return prev; // @17
    }
};
%%
auto digits = in.line();
in.check(1 <= int(digits.size()) && int(digits.size()) <= 44, "digits 长度应在 1 到 44 之间。"s);
for (char symbol : digits) {
    in.check("0123456789"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.numDecodings(digits);
