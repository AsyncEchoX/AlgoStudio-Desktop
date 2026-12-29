class Solution {
public:
    vector<string> removeComments(vector<string>& source) { // @5
        string text = [&] { string text; for (int k = 0; k < int(source.size()); ++k) { if (k) text += "\n"s; text += source[k]; } return text; }() + "\n"s; // @6
        vector<string> result = vector<string>(); // @7
        string line = string(); // @8
        int i = 0; // @9
        int n = int(text.size()); // @10
        while (i < n) { // @11
            if (i + 1 < n && text[i] == '/' && text[i + 1] == '/') { // @12
                while (text[i] != '\n') { // @13
                    i += 1; // @14
                }
                if (int(line.size()) > 0) { // @16
                    result.push_back(line); // @17
                    line.clear(); // @18
                }
                i += 1; // @20
                continue; // @21
            }
            if (i + 1 < n && text[i] == '/' && text[i + 1] == '*') { // @23
                i += 2; // @24
                while (i + 1 < n && !(text[i] == '*' && text[i + 1] == '/')) { // @25
                    i += 1; // @26
                }
                if (!(i + 1 < n)) throw invalid_argument("块注释缺少结束标志。"s); // @28
                i += 2; // @29
                continue; // @30
            }
            if (text[i] == '\n') { // @32
                if (int(line.size()) > 0) { // @33
                    result.push_back(line); // @34
                    line.clear(); // @35
                }
            } else { // @37
                line.push_back(text[i]); // @38
            }
            i += 1; // @40
        }
        return result; // @42
    }
};
%%
int totalIn=in.num();
in.check(totalIn>=1 && totalIn<=12,"请输入 1 至 12 行。");
vector<string> source(totalIn);
for (auto& sIn:source) sIn=in.line();
int lengthIn = 0;
for (const auto& rowIn : source) {
    lengthIn += int(rowIn.size());
    in.check(lengthIn <= 160, "所有代码行合计不超过 160 字符。"s);
    for (char cIn : rowIn) {
        in.check(32 <= static_cast<int>(cIn) && static_cast<int>(cIn) <= 126, "请使用可显示的 ASCII 字符。"s);
    }
}
return s.removeComments(source);
