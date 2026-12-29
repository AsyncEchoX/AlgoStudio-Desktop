class Solution {
public:
    bool checkValidString(const string& text) { // @5
        vector<int> openings = vector<int>(); // @6
        vector<int> stars = vector<int>(); // @7
        for (int i = 0; i < int(text.size()); ++i) { // @8
            if (text[i] == '(') { // @9
                openings.push_back(i); // @10
                continue; // @11
            }
            if (text[i] == '*') { // @13
                stars.push_back(i); // @14
                continue; // @15
            }
            if (int(openings.size()) > 0) { // @17
                openings.pop_back(); // @18
            } else { // @19
                if (int(stars.size()) == 0) { // @20
                    return false; // @21
                }
                stars.pop_back(); // @23
            }
        }
        while (int(openings.size()) > 0) { // @26
            if (int(stars.size()) == 0 || openings.back() > stars.back()) { // @27
                return false; // @28
            }
            stars.pop_back(); // @30
            openings.pop_back(); // @31
        }
        return true; // @33
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 64, "text 长度应在 0 到 64 之间。"s);
for (char symbol : text) {
    in.check("()*"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.checkValidString(text);
