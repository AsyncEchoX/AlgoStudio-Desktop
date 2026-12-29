class Solution {
public:
    int scoreOfParentheses(const string& s) { // @5
        int score = 0; // @6
        vector<int> stack; // @7
        for (char c : s) { // @8
            if (c == '(') { // @9
                stack.push_back(score); // @10
                score = 0; // @11
            } else { // @12
                int outer = stack.back(); // @13
                stack.pop_back(); // 删除栈顶。
                score = outer + max(1, 2 * score); // @14
            }
        }
        return score; // @17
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
