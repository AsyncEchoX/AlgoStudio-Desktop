class Solution {
public:
    int calculate(const string& expr) { // @5
        vector<int> signs = vector<int>(); // @6
        signs.push_back(1); // @7
        int sign = 1; // @8
        int ans = 0; // @9
        int i = 0; // @10
        while (i < int(expr.size())) { // @11
            char ch = expr[i]; // @12
            if ((ch >= '0' && ch <= '9')) { // @13
                int number = 0; // @14
                while (i < int(expr.size()) && (expr[i] >= '0' && expr[i] <= '9')) { // @15
                    number = number * 10 + (expr[i] - '0'); // @16
                    i += 1; // @17
                }
                ans += signs.back() * sign * number; // @19
                sign = 1; // @20
                continue; // @21
            }
            if (ch == '-') { // @23
                sign = -sign; // @24
            }
            if (ch == '(') { // @26
                signs.push_back(signs.back() * sign); // @27
                sign = 1; // @28
            }
            if (ch == ')') { // @30
                signs.pop_back(); // @31
            }
            i += 1; // @33
        }
        return ans; // @35
    }
};
%%
auto expr = in.line();
in.check(0 <= int(expr.size()) && int(expr.size()) <= 100, "expr 长度应在 0 到 100 之间。"s);
for (char symbol : expr) {
    in.check("0123456789 +-()"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
int depth = 0;
bool want = true;
int digits = 0;
for (char token : expr) {
    if (token == ' ') {
        if (digits > 0) {
            digits = -1;
        }
        continue;
    }
    if ((token >= '0' && token <= '9')) {
        in.check(want || digits > 0, "相邻数字中间不能断开。"s);
        digits = std::max(0, digits) + 1;
        in.check(digits <= 7, "每个数最多七位。"s);
        want = false;
    } else {
        digits = 0;
        if (token == '(') {
            in.check(want, "左括号前需要运算符。"s);
            depth += 1;
        } else {
            if (token == ')') {
                in.check(depth > 0 && !want, "右括号缺少匹配。"s);
                depth -= 1;
            } else {
                in.check(!want || token == '-', "一元符号只接受负号。"s);
                want = true;
            }
        }
    }
}
in.check(depth == 0 && !want, "请补全表达式。"s);
return s.calculate(expr);
