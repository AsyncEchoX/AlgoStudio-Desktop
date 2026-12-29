class Solution {
public:
    string reverseString(vector<char>& letters) { // @5
        vector<char> stack = vector<char>(); // @6
        for (char ch : letters) { // @7
            stack.push_back(ch); // @8
        }
        if (int(stack.size()) == 0) { // @10
            return ""s; // @11
        }
        for (int i = 0; i < int(letters.size()); ++i) { // @13
            letters[i] = stack.back(); // @14
            stack.pop_back(); // @15
        }
        return string(letters.begin(), letters.end()); // @17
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
