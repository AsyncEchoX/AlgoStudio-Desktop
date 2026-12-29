class Solution {
public:
    string reverseString(vector<char>& letters) { // @5
        int left = 0; // @6
        int right = int(letters.size()) - 1; // @7
        if (left >= right) { // @8
            return string(letters.begin(), letters.end()); // @9
        }
        while (left < right) { // @11
            char tmp = letters[left]; // @12
            letters[left] = letters[right]; // @13
            letters[right] = tmp; // @14
            left += 1; // @15
            right -= 1; // @16
        }
        return string(letters.begin(), letters.end()); // @18
    }
};
%%
auto lettersText = in.line();
vector<char> letters(lettersText.begin(), lettersText.end());
in.check(0 <= int(letters.size()) && int(letters.size()) <= 80, "letters 长度应在 0 到 80 之间。"s);
for (char symbol : letters) {
    in.check(32 <= static_cast<int>(symbol) && static_cast<int>(symbol) <= 126, "请对照题目限定的字符范围输入。"s);
}
return s.reverseString(letters);
