class Solution {
public:
    string shortestPalindrome(const string& text) { // @5
        int length = int(text.size()); // @6
        while (length > 0) { // @7
            int left = 0; // @8
            int right = length - 1; // @9
            while (left < right && text[left] == text[right]) { // @10
                left += 1; // @11
                right -= 1; // @12
            }
            if (left >= right) { // @14
                break; // @15
            }
            length -= 1; // @17
        }
        string tail = text.substr(length, (int(text.size())) - length); // @19
        return string(tail.rbegin(), tail.rend()) + text; // @20
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 52, "text 长度应在 0 到 52 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.shortestPalindrome(text);
