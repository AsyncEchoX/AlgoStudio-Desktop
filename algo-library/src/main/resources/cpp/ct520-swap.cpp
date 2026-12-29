class Solution {
public:
    string reverseParentheses(const string& s) { // @5
        string out; // @6
        vector<int> starts; // @7
        for (int i = 0; i < int(s.size()); i++) { // @8
            char c = s[i]; // @9
            if (c == '(') { // @10
                starts.push_back(int(out.size())); // @11
            } else if (c == ')') { // @12
                int left = starts.back(); // @13
                starts.pop_back(); // 起点已经记在局部变量中。
                int right = int(out.size()) - 1; // @14
                while (left < right) { // @15
                    char hold = out[left]; // @16
                    out[left] = out[right]; // @17
                    out[right] = hold; // @18
                    left++; // @19
                    right--; // @20
                }
            } else { // @22
                out.push_back(c); // @23
            }
        }
        return out; // @26
    }
};
%%
string text = in.line();
in.check(!text.empty() && text.size() <= 80, "输入长度应为 1 至 80。");
int depth = 0;
for (char ch : text) {
    if (ch == '(') depth++;
    else if (ch == ')') depth--;
    else in.check(ch >= 'a' && ch <= 'z', "仅限小写字母与圆括号。");
    in.check(depth >= 0, "缺少左括号。");
}
in.check(depth == 0, "缺少右括号。");
return s.reverseParentheses(text);
