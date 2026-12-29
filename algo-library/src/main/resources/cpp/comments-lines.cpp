class Solution {
public:
    vector<string> removeComments(vector<string>& source) { // @5
        vector<string> result = vector<string>(); // @6
        bool block = false; // @7
        string line = string(); // @8
        for (const auto& row : source) { // @9
            int i = 0; // @10
            while (i < int(row.size())) { // @11
                bool pair = i + 1 < int(row.size()); // @12
                if (block) { // @13
                    if (pair && row[i] == '*' && row[i + 1] == '/') { // @14
                        block = false; // @15
                        i += 2; // @16
                    } else { // @17
                        i += 1; // @18
                    }
                } else { // @20
                    if (pair && row[i] == '/' && row[i + 1] == '/') { // @21
                        break; // @22
                    }
                    if (pair && row[i] == '/' && row[i + 1] == '*') { // @24
                        block = true; // @25
                        i += 2; // @26
                    } else { // @27
                        line.push_back(row[i]); // @28
                        i += 1; // @29
                    }
                }
            }
            if (!block && int(line.size()) > 0) { // @33
                result.push_back(line); // @34
                line.clear(); // @35
            }
        }
        if (!(!block)) throw invalid_argument("块注释缺少结束标志。"s); // @38
        return result; // @39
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
