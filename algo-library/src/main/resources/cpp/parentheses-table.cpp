class Solution {
public:
    vector<long long> diffWaysToCompute(const string& expression) { // @5
        vector<long long> numbers = vector<long long>(); // @6
        vector<char> ops = vector<char>(); // @7
        int start = 0; // @8
        for (int i = 0; i < int(expression.size()) + 1; ++i) { // @9
            if (i == int(expression.size()) || expression[i] < '0' || expression[i] > '9') { // @10
                numbers.push_back(stoll(expression.substr(start, i - start))); // @11
                if (i < int(expression.size())) { // @12
                    ops.push_back(expression[i]); // @13
                }
                start = i + 1; // @15
            }
        }
        int n = int(numbers.size()); // @18
        vector<vector<vector<long long>>> dp = vector<vector<vector<long long>>>(); // @19
        for (int i = 0; i < n; ++i) { // @20
            dp.push_back(vector<vector<long long>>()); // @21
            for (int j = 0; j < n; ++j) { // @22
                dp[i].push_back(vector<long long>()); // @23
            }
            dp[i][i].push_back(numbers[i]); // @25
        }
        for (int length = 2; length < n + 1; ++length) { // @27
            for (int left = 0; left < n - length + 1; ++left) { // @28
                int right = left + length - 1; // @29
                for (int split = left; split < right; ++split) { // @30
                    for (long long a : dp[left][split]) { // @31
                        for (long long b : dp[split + 1][right]) { // @32
                            long long value = applyOp(a, b, ops[split]); // @33
                            dp[left][right].push_back(value); // @34
                        }
                    }
                }
            }
        }
        return dp[0][n - 1]; // @40
    }

    long long applyOp(long long a, long long b, char op) { // @43
        if (op == '+') { // @44
            return a + b; // @45
        }
        if (op == '-') { // @47
            return a - b; // @48
        }
        return a * b; // @50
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
