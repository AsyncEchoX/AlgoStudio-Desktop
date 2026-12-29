class Solution {
public:
    string minRemoveToMakeValid(const string& text) { // @5
        string first = string(); // @6
        int balance = 0; // @7
        for (char ch : text) { // @8
            if (ch == '(') { // @9
                balance += 1; // @10
            }
            if (ch == ')') { // @12
                if (balance == 0) { // @13
                    continue; // @14
                }
                balance -= 1; // @16
            }
            first.push_back(ch); // @18
        }
        string out = string(); // @20
        balance = 0; // @21
        for (int i = int(first.size()) - 1; i > -1; --i) { // @22
            char ch = first[i]; // @23
            if (ch == ')') { // @24
                balance += 1; // @25
            }
            if (ch == '(') { // @27
                if (balance == 0) { // @28
                    continue; // @29
                }
                balance -= 1; // @31
            }
            out.push_back(ch); // @33
        }
        return string(out.rbegin(), out.rend()); // @35
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 64, "text 长度应在 0 到 64 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz()"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.minRemoveToMakeValid(text);
