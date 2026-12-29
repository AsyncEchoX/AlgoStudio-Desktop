class Solution {
public:
    int calculate(const string& expr) { // @5
        vector<int> saved = vector<int>(); // @6
        int total = 0; // @7
        int sign = 1; // @8
        int i = 0; // @9
        while (i < int(expr.size())) { // @10
            char token = expr[i]; // @11
            if (token == '(') { // @12
                saved.push_back(total); // @13
                saved.push_back(sign); // @14
                total = 0; // @15
                sign = 1; // @16
            }
            if (token == ')') { // @18
                total *= saved.back(); // @19
                saved.pop_back(); // @20
                total += saved.back(); // @21
                saved.pop_back(); // @22
                sign = 1; // @23
            }
            if (token == '-') { // @25
                sign = -sign; // @26
            }
            if ((token >= '0' && token <= '9')) { // @28
                int value = 0; // @29
                while (i < int(expr.size()) && (expr[i] >= '0' && expr[i] <= '9')) { // @30
                    value = value * 10 + (expr[i] - '0'); // @31
                    i += 1; // @32
                }
                total += sign * value; // @34
                sign = 1; // @35
            } else { // @36
                i += 1; // @37
            }
        }
        return total; // @40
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
