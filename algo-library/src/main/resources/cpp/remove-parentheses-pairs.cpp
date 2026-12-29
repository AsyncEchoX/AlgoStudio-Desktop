class Solution {
public:
    string minRemoveToMakeValid(const string& text) { // @5
        vector<int> stack = vector<int>(); // @6
        vector<bool> drop = vector<bool>(int(text.size())); // @7
        for (int i = 0; i < int(text.size()); ++i) { // @8
            if (text[i] == '(') { // @9
                stack.push_back(i); // @10
            }
            if (text[i] == ')') { // @12
                if (int(stack.size()) > 0) { // @13
                    stack.pop_back(); // @14
                } else { // @15
                    drop[i] = true; // @16
                }
            }
        }
        for (int pos : stack) { // @20
            drop[pos] = true; // @21
        }
        string out = string(); // @23
        for (int i = 0; i < int(text.size()); ++i) { // @24
            if (!bool(drop[i])) { // @25
                out.push_back(text[i]); // @26
            }
        }
        return out; // @29
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 64, "text 长度应在 0 到 64 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz()"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.minRemoveToMakeValid(text);
