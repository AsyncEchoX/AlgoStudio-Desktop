class Solution {
public:
    int calculate(const string& text) { // @5
        vector<int> numbers = vector<int>(); // @6
        vector<char> ops = vector<char>(); // @7
        int i = 0; // @8
        while (i < int(text.size())) { // @9
            char ch = text[i]; // @10
            if ((ch >= '0' && ch <= '9')) { // @11
                int value = 0; // @12
                while (i < int(text.size()) && (text[i] >= '0' && text[i] <= '9')) { // @13
                    value = value * 10 + (text[i] - '0'); // @14
                    i += 1; // @15
                }
                numbers.push_back(value); // @17
                continue; // @18
            }
            if (ch == '(') { // @20
                ops.push_back(ch); // @21
            } else { // @22
                if (ch != ' ') { // @23
                    while (int(ops.size()) > 0 && ops.back() != '(') { // @24
                        if ("*/"s.find(ch) != string::npos && "+-"s.find(ops.back()) != string::npos) { // @25
                            break; // @26
                        }
                        reduceTop(numbers, ops); // @28
                    }
                    if (ch == ')') { // @30
                        ops.pop_back(); // @31
                    } else { // @32
                        ops.push_back(ch); // @33
                    }
                }
            }
            i += 1; // @37
        }
        while (int(ops.size()) > 0) { // @39
            reduceTop(numbers, ops); // @40
        }
        return numbers[0]; // @42
    }

    void reduceTop(vector<int>& numbers, vector<char>& ops) { // @45
        int right = numbers.back(); // @46
        numbers.pop_back(); // @47
        int left = numbers.back(); // @48
        numbers.pop_back(); // @49
        char symbol = ops.back(); // @50
        ops.pop_back(); // @51
        if (symbol == '+') { // @52
            numbers.push_back(left + right); // @53
        }
        if (symbol == '-') { // @55
            numbers.push_back(left - right); // @56
        }
        if (symbol == '*') { // @58
            numbers.push_back(left * right); // @59
        }
        if (symbol == '/') { // @61
            if (!(right != 0)) throw invalid_argument("除数不能为零。"s); // @62
            numbers.push_back(left / right); // @63
        }
        return; // @65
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
