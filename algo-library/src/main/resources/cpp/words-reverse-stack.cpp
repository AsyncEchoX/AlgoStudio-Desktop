class Solution {
public:
    string reverseWords(const string& text) { // @5
        vector<char> stack = vector<char>(); // @6
        string out = string(); // @7
        for (int i = 0; i < int(text.size()) + 1; ++i) { // @8
            if (i < int(text.size()) && text[i] != ' ') { // @9
                stack.push_back(text[i]); // @10
                continue; // @11
            }
            while (int(stack.size()) > 0) { // @13
                out.push_back(stack.back()); // @14
                stack.pop_back(); // @15
            }
            if (i < int(text.size())) { // @17
                out.push_back(' '); // @18
            }
        }
        return out; // @21
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 80, "text 长度应在 0 到 80 之间。"s);
for (char symbol : text) {
    in.check(32 <= static_cast<int>(symbol) && static_cast<int>(symbol) <= 126, "请对照题目限定的字符范围输入。"s);
}
return s.reverseWords(text);
