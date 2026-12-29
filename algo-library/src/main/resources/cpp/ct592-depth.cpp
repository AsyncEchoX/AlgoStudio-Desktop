class Solution {
public:
    int scoreOfParentheses(const string& s) { // @5
        int score = 0; // @6
        int depth = 0; // @7
        for (int i = 0; i < int(s.size()); i++) { // @8
            if (s[i] == '(') { // @9
                depth++; // @10
            } else { // @11
                depth--; // @12
                if (s[i - 1] == '(') { // @13
                    score += 1 << depth; // @14
                }
            }
        }
        return score; // @18
    }
};
%%
string a=in.line();
in.check(a.size()>=2 && a.size()<=50 && a.find_first_not_of("()")==string::npos, "需 2 至 50 个圆括号。");
int d=0;
for(char c:a) {
    d+=c=='('?1:-1;
    in.check(d>=0,"缺少左括号。");
}
in.check(d==0,"括号不配对。");
return s.scoreOfParentheses(a);
