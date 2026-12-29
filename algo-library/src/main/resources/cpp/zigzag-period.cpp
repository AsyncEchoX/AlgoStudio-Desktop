class Solution {
public:
    string convert(const string& text, int numRows) { // @5
        if (numRows == 1 || numRows >= int(text.size())) { // @6
            return text; // @7
        }
        int cycle = 2 * numRows - 2; // @9
        string out = string(); // @10
        for (int row = 0; row < numRows; ++row) { // @11
            int start = 0; // @12
            while (start + row < int(text.size())) { // @13
                out.push_back(text[start + row]); // @14
                int other = start + cycle - row; // @15
                if ((0 < row && row < numRows - 1) && other < int(text.size())) { // @16
                    out.push_back(text[other]); // @17
                }
                start += cycle; // @19
            }
        }
        return out; // @22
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
