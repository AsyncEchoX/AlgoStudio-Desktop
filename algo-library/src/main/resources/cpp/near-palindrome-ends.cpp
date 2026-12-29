class Solution {
public:
    bool validPalindrome(const string& text) { // @5
        int left = 0; // @6
        int right = int(text.size()) - 1; // @7
        while (left < right && text[left] == text[right]) { // @8
            left += 1; // @9
            right -= 1; // @10
        }
        if (left >= right) { // @12
            return true; // @13
        }
        bool removeLeft = palindrome(text, left + 1, right); // @15
        if (removeLeft) { // @16
            return true; // @17
        }
        bool removeRight = palindrome(text, left, right - 1); // @19
        return removeRight; // @20
    }

    bool palindrome(const string& text, int left, int right) { // @23
        while (left < right) { // @24
            if (text[left] != text[right]) { // @25
                return false; // @26
            }
            left += 1; // @28
            right -= 1; // @29
        }
        return true; // @31
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 60, "text 长度应在 0 到 60 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.validPalindrome(text);
