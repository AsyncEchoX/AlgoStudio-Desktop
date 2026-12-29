class Solution {
public:
    bool isAdditiveNumber(const string& text) { // @5
        bool valid = extend(text, 0, 0, 0, 0); // @6
        return valid; // @7
    }

    bool extend(const string& text, int start, int count, long long a, long long b) { // @10
        if (start == int(text.size())) { // @11
            return count >= 3; // @12
        }
        long long value = 0LL; // @14
        for (int end = start; end < std::min(int(text.size()), start + 18); ++end) { // @15
            if (end > start && text[start] == '0') { // @16
                break; // @17
            }
            if (count < 2 && int(text.size()) - end - 1 < end - start + 1) { // @19
                break; // @20
            }
            value = value * 10 + (text[end] - '0'); // @22
            if (count >= 2 && value < a + b) { // @23
                continue; // @24
            }
            if (count >= 2 && value > a + b) { // @26
                break; // @27
            }
            bool ok = extend(text, end + 1, count + 1, b, value); // @29
            if (ok) { // @30
                return true; // @31
            }
        }
        return false; // @34
    }
};
%%
auto text = in.line();
in.check(3 <= int(text.size()) && int(text.size()) <= 35, "text 长度应在 3 到 35 之间。"s);
for (char symbol : text) {
    in.check("0123456789"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.isAdditiveNumber(text);
