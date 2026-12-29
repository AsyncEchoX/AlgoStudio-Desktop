class Solution {
public:
    string add36(const string& a, const string& b) { // @5
        string alphabet = "0123456789abcdefghijklmnopqrstuvwxyz"s; // @6
        int n = std::max(int(a.size()), int(b.size())); // @7
        vector<int> digits = vector<int>(n + 1); // @8
        for (int i = 0; i < int(a.size()); ++i) { // @9
            digits[n - i] += int(alphabet.find(a[int(a.size()) - 1 - i])); // @10
        }
        for (int j = 0; j < int(b.size()); ++j) { // @12
            digits[n - j] += int(alphabet.find(b[int(b.size()) - 1 - j])); // @13
        }
        for (int k = n; k > 0; --k) { // @15
            digits[k - 1] += digits[k] / 36; // @16
            digits[k] %= 36; // @17
        }
        string out = string(); // @19
        for (int i = 0; i < n + 1; ++i) { // @20
            if (digits[i] != 0 || int(out.size()) > 0 || i == n) { // @21
                out.push_back(alphabet[digits[i]]); // @22
            }
        }
        return out; // @25
    }
};
%%
auto a = in.line();
auto b = in.line();
in.check(1 <= int(a.size()) && int(a.size()) <= 80, "a 长度应在 1 到 80 之间。"s);
for (char symbol : a) {
    in.check("0123456789abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(1 <= int(b.size()) && int(b.size()) <= 80, "b 长度应在 1 到 80 之间。"s);
for (char symbol : b) {
    in.check("0123456789abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.add36(a, b);
