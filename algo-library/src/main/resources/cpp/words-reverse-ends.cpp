class Solution {
public:
    string reverseWords(const string& text) { // @5
        vector<char> letters = vector<char>(text.begin(), text.end()); // @6
        int start = 0; // @7
        while (start < int(letters.size())) { // @8
            int end = start; // @9
            while (end < int(letters.size()) && letters[end] != ' ') { // @10
                end += 1; // @11
            }
            int left = start; // @13
            int right = end - 1; // @14
            while (left < right) { // @15
                char tmp = letters[left]; // @16
                letters[left] = letters[right]; // @17
                letters[right] = tmp; // @18
                left += 1; // @19
                right -= 1; // @20
            }
            start = end + 1; // @22
        }
        if (int(letters.size()) == 0) { // @24
            return ""s; // @25
        }
        return string(letters.begin(), letters.end()); // @27
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 80, "text 长度应在 0 到 80 之间。"s);
for (char symbol : text) {
    in.check(32 <= static_cast<int>(symbol) && static_cast<int>(symbol) <= 126, "请对照题目限定的字符范围输入。"s);
}
return s.reverseWords(text);
