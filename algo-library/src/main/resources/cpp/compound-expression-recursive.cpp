class Solution {
public:
    int calculate(const string& text) { // @5
        vector<int> cursor = vector<int>(1); // @6
        int result = evaluate(text, cursor); // @7
        return result; // @8
    }

    int evaluate(const string& text, vector<int>& cursor) { // @11
        int total = 0; // @12
        int term = 0; // @13
        char op = '+'; // @14
        while (cursor[0] < int(text.size())) { // @15
            char ch = text[cursor[0]]; // @16
            cursor[0] += 1; // @17
            if (ch == ' ') { // @18
                continue; // @19
            }
            if (ch == ')') { // @21
                break; // @22
            }
            if ("+-*/"s.find(ch) != string::npos) { // @24
                op = ch; // @25
                continue; // @26
            }
            int value = 0; // @28
            if (ch == '(') { // @29
                value = evaluate(text, cursor); // @30
            } else { // @31
                value = (ch - '0'); // @32
                while (cursor[0] < int(text.size()) && (text[cursor[0]] >= '0' && text[cursor[0]] <= '9')) { // @33
                    value = value * 10 + (text[cursor[0]] - '0'); // @34
                    cursor[0] += 1; // @35
                }
            }
            if (op == '+' || op == '-') { // @38
                total += term; // @39
                term = op == '+' ? value : -value; // @40
            }
            if (op == '*') { // @42
                term *= value; // @43
            }
            if (op == '/') { // @45
                if (!(value != 0)) throw invalid_argument("除数不能为零。"s); // @46
                term = term / value; // @47
            }
        }
        return total + term; // @50
    }
};
%%
auto text = in.line();
in.check(1 <= int(text.size()) && int(text.size()) <= 64, "text 长度应在 1 到 64 之间。"s);
for (char symbol : text) {
    in.check("0123456789+-*/() "s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
int depthIn = 0;
bool need = true;
bool numberPart = false;
int digitsIn = 0;
for (char chIn : text) {
    if (chIn == ' ') {
        numberPart = false;
        continue;
    }
    if ((chIn >= '0' && chIn <= '9')) {
        in.check(need || numberPart, "相邻整数之间需要运算符。"s);
        need = false;
        numberPart = true;
        digitsIn += 1;
        continue;
    }
    numberPart = false;
    if (chIn == '(') {
        in.check(need, "左括号之前缺少运算符。"s);
        depthIn += 1;
    } else {
        if (chIn == ')') {
            in.check(!need && depthIn > 0, "括号不匹配或括号内不完整。"s);
            depthIn -= 1;
        } else {
            in.check(!need, "运算符前需要数字或右括号。"s);
            need = true;
        }
    }
}
in.check(digitsIn <= 9 && !need && depthIn == 0, "最多 9 个数字字符，表达式须完整且括号配对。"s);
return s.calculate(text);
