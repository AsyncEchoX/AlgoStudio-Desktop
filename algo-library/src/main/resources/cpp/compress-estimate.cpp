class Solution {
public:
    string compressString(const string& text) { // @5
        int length = 0; // @6
        int run = 0; // @7
        for (int i = 0; i < int(text.size()); ++i) { // @8
            run += 1; // @9
            if (i + 1 == int(text.size()) || text[i + 1] != text[i]) { // @10
                string digits = to_string(run); // @11
                length += 1 + int(digits.size()); // @12
                run = 0; // @13
            }
        }
        if (length >= int(text.size())) { // @16
            return text; // @17
        }
        string out = string(); // @19
        for (int i = 0; i < int(text.size()); ++i) { // @20
            run += 1; // @21
            if (i + 1 == int(text.size()) || text[i + 1] != text[i]) { // @22
                out.push_back(text[i]); // @23
                out.append(to_string(run)); // @24
                run = 0; // @25
            }
        }
        return out; // @28
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 100, "text 长度应在 0 到 100 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.compressString(text);
