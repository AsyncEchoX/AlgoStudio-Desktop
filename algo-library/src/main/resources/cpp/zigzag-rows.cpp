class Solution {
public:
    string convert(const string& text, int numRows) { // @5
        if (numRows == 1 || numRows >= int(text.size())) { // @6
            return text; // @7
        }
        vector<string> rows = vector<string>(); // @9
        for (int i = 0; i < numRows; ++i) { // @10
            rows.push_back(string()); // @11
        }
        int row = 0; // @13
        int direction = 1; // @14
        for (char ch : text) { // @15
            rows[row].push_back(ch); // @16
            if (row == 0) { // @17
                direction = 1; // @18
            }
            if (row == numRows - 1) { // @20
                direction = -1; // @21
            }
            row += direction; // @23
        }
        vector<string> parts = vector<string>(); // @25
        for (string item : rows) { // @26
            parts.push_back(item); // @27
        }
        return [&] { string text; for (int k = 0; k < int(parts.size()); ++k) { if (k) text += ""s; text += parts[k]; } return text; }(); // @29
    }
};
%%
auto text = in.line();
auto numRows = in.num();
in.check(0 <= int(text.size()) && int(text.size()) <= 72, "text 长度应在 0 到 72 之间。"s);
for (char symbol : text) {
    in.check(32 <= static_cast<int>(symbol) && static_cast<int>(symbol) <= 126, "请对照题目限定的字符范围输入。"s);
}
in.check(1 <= numRows && numRows <= 72, "numRows 取值为 1 至 72。"s);
return s.convert(text, numRows);
