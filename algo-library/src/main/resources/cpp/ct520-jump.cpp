class Solution {
public:
    string reverseParentheses(const string& s) { // @5
        int n = int(s.size()); // @6
        vector<int> mate(n); // @7
        vector<int> open; // @8
        for (int j = 0; j < n; j++) { // @9
            char c = s[j]; // @10
            if (c == '(') { // @11
                open.push_back(j); // @12
            } else if (c == ')') { // @13
                int left = open.back(); // @14
                open.pop_back(); // 移走已经匹配的左端。
                mate[left] = j; // @15
                mate[j] = left; // @16
            }
        }
        string out; // @19
        int i = 0; // @20
        int dir = 1; // @21
        while (i >= 0 && i < n) { // @22
            char c = s[i]; // @23
            if (c == '(' || c == ')') { // @24
                i = mate[i]; // @25
                dir = -dir; // @26
            } else { // @27
                out.push_back(c); // @28
            }
            i += dir; // @30
        }
        return out; // @32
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
