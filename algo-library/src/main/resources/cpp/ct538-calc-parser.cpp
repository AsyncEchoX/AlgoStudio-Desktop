class Solution {
public:
    int i; // @5
    int calculate(const string& s) { // @6
        i = 0; // @7
        long long sum = term(s, 1); // @8
        while (i < int(s.size())) { // @9
            char op = s[i++]; // @10
            if (op != '+' && op != '-') throw invalid_argument("需要加号或减号"); // @11
            long long next = term(s, op == '+' ? 1 : -1); // @12
            sum += next; // @13
        }
        if (sum < INT_MIN || sum > INT_MAX) throw invalid_argument("结果越界"); // @15
        return (int) sum; // @16
    }
    long long term(const string& s, int sign) { // @18
        long long value = sign * number(s); // @19
        while (true) { // @20
            skip(s); // @21
            if (i == int(s.size()) || (s[i] != '*' && s[i] != '/')) { // @22
                return value; // @23
            }
            char op = s[i++]; // @25
            long long num = number(s); // @26
            if (op == '/' && num == 0) throw invalid_argument("除数不能为 0"); // @27
            value = op == '*' ? value * num : value / num; // @28
            if (value < INT_MIN || value > INT_MAX) throw invalid_argument("中间项越界"); // @29
        }
    }
    void skip(const string& s) { // @32
        while (i < int(s.size()) && s[i] == ' ') { // @33
            i++; // @34
        }
    }
    long long number(const string& s) { // @37
        skip(s); // @38
        if (i == int(s.size()) || s[i] < '0' || s[i] > '9') throw invalid_argument("此处需要数字"); // @39
        long long num = 0; // @40
        while (i < int(s.size()) && s[i] >= '0' && s[i] <= '9') { // @41
            num = num * 10 + s[i++] - '0'; // @42
            if (num > INT_MAX) throw invalid_argument("数值过大"); // @43
        }
        return num; // @45
    }
};
%%
auto x=in.line();
in.check(x.size()<=128,"最多 128 个字符");
return s.calculate(x);
