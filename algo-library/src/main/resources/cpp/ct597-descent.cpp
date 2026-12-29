class Solution {
public:
    bool parseBoolExpr(const string& s) { // @5
        vector<int> pos{0}; // @6
        bool result = visit(s, pos); // @7
        return result; // @8
    }

    bool visit(const string& s, vector<int>& pos) { // @11
        char op = s[pos[0]]; // @12
        pos[0]++; // @13
        if (op == 't' || op == 'f') { // @14
            return op == 't'; // @15
        }
        pos[0]++; // @17
        bool value = visit(s, pos); // @18
        while (s[pos[0]] == ',') { // @19
            pos[0]++; // @20
            bool arg = visit(s, pos); // @21
            value = op == '&' ? value && arg : value || arg; // @22
        }
        pos[0]++; // @24
        return op == '!' ? !value : value; // @25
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
