class Solution {
public:
    vector<long long> diffWaysToCompute(const string& expression) { // @5
        vector<long long> result = divide(expression, 0, int(expression.size())); // @6
        return result; // @7
    }

    vector<long long> divide(const string& text, int left, int right) { // @10
        vector<long long> result = vector<long long>(); // @11
        for (int i = left; i < right; ++i) { // @12
            char op = text[i]; // @13
            if ('0' <= op && op <= '9') { // @14
                continue; // @15
            }
            vector<long long> first = divide(text, left, i); // @17
            vector<long long> second = divide(text, i + 1, right); // @18
            for (long long a : first) { // @19
                for (long long b : second) { // @20
                    long long value = applyOp(a, b, op); // @21
                    result.push_back(value); // @22
                }
            }
        }
        if (int(result.size()) == 0) { // @26
            result.push_back(stoll(text.substr(left, right - left))); // @27
        }
        return result; // @29
    }

    long long applyOp(long long a, long long b, char op) { // @32
        if (op == '+') { // @33
            return a + b; // @34
        }
        if (op == '-') { // @36
            return a - b; // @37
        }
        return a * b; // @39
    }
};
%%
auto expression = in.line();
in.check(1 <= int(expression.size()) && int(expression.size()) <= 17, "expression 长度应在 1 到 17 之间。"s);
for (char symbol : expression) {
    in.check("0123456789+-*"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
int countIn = 0;
int pIn = 0;
while (pIn < int(expression.size())) {
    int startIn = pIn;
    while (pIn < int(expression.size()) && ('0' <= expression[pIn] && expression[pIn] <= '9')) {
        pIn += 1;
    }
    in.check((1 <= pIn - startIn && pIn - startIn <= 2) && (pIn == startIn + 1 || expression[startIn] != '0'), "请输入 0 至 99 的整数，数字间用一个运算符连接。"s);
    countIn += 1;
    if (pIn < int(expression.size())) {
        pIn += 1;
        in.check(pIn < int(expression.size()), "表达式不能以运算符结束。"s);
    }
}
in.check(countIn <= 6, "至多包含六个数字。"s);
return s.diffWaysToCompute(expression);
