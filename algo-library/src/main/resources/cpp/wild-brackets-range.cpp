class Solution {
public:
    bool checkValidString(const string& text) { // @5
        int low = 0; // @6
        int high = 0; // @7
        for (char ch : text) { // @8
            low += ch == '(' ? 1 : -1; // @9
            high += ch == ')' ? -1 : 1; // @10
            if (high < 0) { // @11
                return false; // @12
            }
            low = std::max(low, 0); // @14
        }
        return low == 0; // @16
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 64, "text 长度应在 0 到 64 之间。"s);
for (char symbol : text) {
    in.check("()*"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.checkValidString(text);
