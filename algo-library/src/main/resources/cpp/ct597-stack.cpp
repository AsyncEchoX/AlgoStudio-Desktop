class Solution {
public:
    bool parseBoolExpr(const string& s) { // @5
        vector<char> stack; // @6
        for (char c : s) { // @7
            if (c == ',') { // @8
                continue; // @9
            }
            if (c != ')') { // @11
                stack.push_back(c); // @12
                continue; // @13
            }
            bool yes = false, no = false; // @15
            while (stack.back() != '(') { // @16
                char v = stack.back(); // @17
                stack.pop_back(); // 移除读出的值。
                yes |= v == 't'; // @18
                no |= v == 'f'; // @19
            }
            stack.pop_back(); // @21
            char op = stack.back(); // @22
            stack.pop_back(); // 移除运算符。
            bool value = op == '!' ? no : op == '&' ? !no : yes; // @23
            stack.push_back(value ? 't' : 'f'); // @24
        }
        return stack.back() == 't'; // @26
    }
};
%%
string a=in.line();
in.check(!a.empty() && a.size()<=80, "表达式长度 1 至 80。");
vector<char> ops;
bool need=true;
for (int i=0;i<int(a.size());i++) {
    char c=a[i];
    if (need) {
        if (c=='t' || c=='f') need=false;
        else {
            in.check(string("!&|").find(c)!=string::npos && ++i<int(a.size()) && a[i]=='(', "需要常量或运算符与左括号。");
            ops.push_back(c);
        }
    } else {
        in.check(!ops.empty(), "多余的符号。");
        if (c==')') ops.pop_back();
        else {
            in.check(c==',' && ops.back()!='!', "参数或分隔符有误。");
            need=true;
        }
    }
}
in.check(!need && ops.empty(),"表达式未完成。");
return s.parseBoolExpr(a);
