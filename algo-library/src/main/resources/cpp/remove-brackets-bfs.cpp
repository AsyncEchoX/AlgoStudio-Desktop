class Solution {
public:
    vector<string> removeInvalidParentheses(const string& text) { // @5
        vector<string> level = vector<string>(); // @6
        level.push_back(text); // @7
        vector<string> ans = vector<string>(); // @8
        while (int(level.size()) > 0) { // @9
            for (const auto& word : level) { // @10
                int balance = 0; // @11
                for (char ch : word) { // @12
                    if (ch == '(') { // @13
                        balance += 1; // @14
                    }
                    if (ch == ')') { // @16
                        balance -= 1; // @17
                    }
                    if (balance < 0) { // @19
                        break; // @20
                    }
                }
                if (balance == 0) { // @23
                    ans.push_back(word); // @24
                }
            }
            if (int(ans.size()) > 0) { // @27
                sort(ans.begin(), ans.end()); // @28
                return ans; // @29
            }
            vector<string> following = vector<string>(); // @31
            unordered_set<string> seen = unordered_set<string>(); // @32
            for (const auto& word : level) { // @33
                for (int i = 0; i < int(word.size()); ++i) { // @34
                    if (word[i] != '(' && word[i] != ')') { // @35
                        continue; // @36
                    }
                    if (i > 0 && word[i] == word[i - 1]) { // @38
                        continue; // @39
                    }
                    string child = word.substr(0, i - 0) + word.substr(i + 1, (int(word.size())) - (i + 1)); // @41
                    if (!seen.contains(child)) { // @42
                        seen.insert(child); // @43
                        following.push_back(child); // @44
                    }
                }
            }
            level = following; // @48
        }
        return {}; // @50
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
