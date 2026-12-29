class Solution {
public:
    int monotoneIncreasingDigits(int n) { // @5
        string text = to_string(n); // @6
        vector<char> digits = vector<char>(text.begin(), text.end()); // @7
        int mark = int(digits.size()); // @8
        for (int i = int(digits.size()) - 1; i > 0; --i) { // @9
            if (digits[i - 1] > digits[i]) { // @10
                digits[i - 1] = char(static_cast<int>(digits[i - 1]) - 1); // @11
                mark = i; // @12
            }
        }
        for (int i = mark; i < int(digits.size()); ++i) { // @15
            digits[i] = '9'; // @16
        }
        return stoi(string(digits.begin(), digits.end())); // @18
    }
};
%%
auto n = in.num();
in.check(0 <= n && n <= 1000000000, "n 取值为 0 至 1000000000。"s);
return s.monotoneIncreasingDigits(n);
