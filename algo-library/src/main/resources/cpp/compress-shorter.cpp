class Solution {
public:
    string compressString(const string& text) { // @5
        string out = string(); // @6
        int start = 0; // @7
        while (start < int(text.size())) { // @8
            int end = start + 1; // @9
            while (end < int(text.size()) && text[end] == text[start]) { // @10
                end += 1; // @11
            }
            out.push_back(text[start]); // @13
            string count = to_string(end - start); // @14
            for (char ch : count) { // @15
                out.push_back(ch); // @16
            }
            if (int(out.size()) >= int(text.size())) { // @18
                return text; // @19
            }
            start = end; // @21
        }
        return out; // @23
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 100, "text 长度应在 0 到 100 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.compressString(text);
