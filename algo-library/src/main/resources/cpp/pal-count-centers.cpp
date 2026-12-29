class Solution {
public:
    int countSubstrings(const string& text) { // @5
        int total = 0; // @6
        for (int center = 0; center < 2 * int(text.size()) - 1; ++center) { // @7
            int left = center / 2; // @8
            int right = left + center % 2; // @9
            while (left >= 0 && right < int(text.size()) && text[left] == text[right]) { // @10
                total += 1; // @11
                left -= 1; // @12
                right += 1; // @13
            }
        }
        return total; // @16
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 48, "text 长度应在 0 到 48 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.countSubstrings(text);
