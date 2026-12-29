class Solution {
public:
    bool isPalindrome(const string& text) { // @5
        string clean = string(); // @6
        for (char ch : text) { // @7
            if (bool(isalnum((unsigned char) ch))) { // @8
                clean.push_back(char(tolower((unsigned char) ch))); // @9
            }
        }
        string word = clean; // @12
        string backward = string(word.rbegin(), word.rend()); // @13
        return word == backward; // @14
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 100, "text 长度应在 0 到 100 之间。"s);
for (char symbol : text) {
    in.check(32 <= static_cast<int>(symbol) && static_cast<int>(symbol) <= 126, "请对照题目限定的字符范围输入。"s);
}
return s.isPalindrome(text);
