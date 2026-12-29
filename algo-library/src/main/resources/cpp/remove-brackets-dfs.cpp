class Solution {
public:
    vector<string> removeInvalidParentheses(const string& text) { // @5
        int left = 0; // @6
        int right = 0; // @7
        for (char ch : text) { // @8
            if (ch == '(') { // @9
                left += 1; // @10
            }
            if (ch == ')') { // @12
                if (left > 0) { // @13
                    left -= 1; // @14
                } else { // @15
                    right += 1; // @16
                }
            }
        }
        vector<string> ans = vector<string>(); // @20
        unordered_set<string> seen = unordered_set<string>(); // @21
        build(text, 0, left, right, 0, ""s, seen, ans); // @22
        sort(ans.begin(), ans.end()); // @23
        return ans; // @24
    }

    void build(const string& text, int pos, int left, int right, int balance, const string& path, unordered_set<string>& seen, vector<string>& ans) { // @27
        if (int(text.size()) - pos < left + right + balance) { // @28
            return; // @29
        }
        if (pos == int(text.size())) { // @31
            if (left == 0 && right == 0 && balance == 0 && !seen.contains(path)) { // @32
                seen.insert(path); // @33
                ans.push_back(path); // @34
            }
            return; // @36
        }
        char ch = text[pos]; // @38
        if (ch == '(') { // @39
            if (left > 0) { // @40
                build(text, pos + 1, left - 1, right, balance, path, seen, ans); // @41
            }
            build(text, pos + 1, left, right, balance + 1, path + ch, seen, ans); // @43
            return; // @44
        }
        if (ch == ')') { // @46
            if (right > 0) { // @47
                build(text, pos + 1, left, right - 1, balance, path, seen, ans); // @48
            }
            if (balance > 0) { // @50
                build(text, pos + 1, left, right, balance - 1, path + ch, seen, ans); // @51
            }
            return; // @53
        }
        build(text, pos + 1, left, right, balance, path + ch, seen, ans); // @55
        return; // @56
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 13, "text 长度应在 0 到 13 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz()"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
auto values=s.removeInvalidParentheses(text);
if (values.size()==1 && values[0].empty()) values[0]="空串";
return values;
