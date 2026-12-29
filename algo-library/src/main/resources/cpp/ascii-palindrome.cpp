class Solution {
public:
    bool isPalindrome(const string& text) { // @5
        int left = 0; // @6
        int right = int(text.size()) - 1; // @7
        while (left < right) { // @8
            if (!bool(isalnum((unsigned char) text[left]))) { // @9
                left += 1; // @10
                continue; // @11
            }
            if (!bool(isalnum((unsigned char) text[right]))) { // @13
                right -= 1; // @14
                continue; // @15
            }
            if (char(tolower((unsigned char) text[left])) != char(tolower((unsigned char) text[right]))) { // @17
                return false; // @18
            }
            left += 1; // @20
            right -= 1; // @21
        }
        return true; // @23
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 100, "text 长度应在 0 到 100 之间。"s);
for (char symbol : text) {
    in.check(32 <= static_cast<int>(symbol) && static_cast<int>(symbol) <= 126, "请对照题目限定的字符范围输入。"s);
}
return s.isPalindrome(text);
