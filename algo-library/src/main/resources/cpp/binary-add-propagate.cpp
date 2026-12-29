class Solution {
public:
    string addBinary(const string& a, const string& b) { // @5
        int n = std::max(int(a.size()), int(b.size())); // @6
        vector<char> out = vector<char>(n + 1); // @7
        out[0] = '0'; // @8
        int zero = 0; // @9
        for (int p = 1; p < n + 1; ++p) { // @10
            int i = p - 1 - (n - int(a.size())); // @11
            int j = p - 1 - (n - int(b.size())); // @12
            int first = i >= 0 ? static_cast<int>(a[i]) - static_cast<int>('0') : 0; // @13
            int second = j >= 0 ? static_cast<int>(b[j]) - static_cast<int>('0') : 0; // @14
            int value = first + second; // @15
            if (value == 2) { // @16
                out[zero] = '1'; // @17
                for (int k = zero + 1; k < p; ++k) { // @18
                    out[k] = '0'; // @19
                }
            }
            out[p] = char(static_cast<int>('0') + value % 2); // @22
            if (value != 1) { // @23
                zero = p; // @24
            }
        }
        string answer = string(out.begin(), out.end()); // @27
        if (answer[0] == '0') { // @28
            return answer.substr(1, (int(answer.size())) - 1); // @29
        }
        return answer; // @31
    }
};
%%
auto a = in.line();
auto b = in.line();
in.check(1 <= int(a.size()) && int(a.size()) <= 64, "a 长度应在 1 到 64 之间。"s);
for (char symbol : a) {
    in.check("01"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(int(a.size()) == 1 || a[0] != '0', "请去掉前导零。"s);
in.check(1 <= int(b.size()) && int(b.size()) <= 64, "b 长度应在 1 到 64 之间。"s);
for (char symbol : b) {
    in.check("01"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(int(b.size()) == 1 || b[0] != '0', "请去掉前导零。"s);
return s.addBinary(a, b);
