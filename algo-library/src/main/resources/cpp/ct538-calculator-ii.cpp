class Solution {
public:
    int calculate(const string& s) { // @5
        long long sum = 0, term = 0; // @6
        int i = 0, n = int(s.size()); // @7
        char op = '+'; // @8
        while (true) { // @9
            while (i < n && s[i] == ' ') i++; // @10
            if (i == n || s[i] < '0' || s[i] > '9') throw invalid_argument("此处需要数字"); // @11
            long long num = 0; // @12
            while (i < n && s[i] >= '0' && s[i] <= '9') { // @13
                num = num * 10 + s[i++] - '0'; // @14
                if (num > INT_MAX) throw invalid_argument("数值过大"); // @15
            }
            if (op == '+' || op == '-') { // @17
                sum += term; // @18
                term = op == '+' ? num : -num; // @19
            } else if (op == '*') { // @20
                term *= num; // @21
            } else { // @22
                if (num == 0) throw invalid_argument("除数不能为 0"); // @23
                term /= num; // @24
            }
            if (term < INT_MIN || term > INT_MAX) throw invalid_argument("中间项越界"); // @26
            while (i < n && s[i] == ' ') i++; // @27
            if (i == n) break; // @28
            op = s[i++]; // @29
            if (string("+-*/").find(op) == string::npos) throw invalid_argument("需要运算符"); // @30
        }
        if (sum + term < INT_MIN || sum + term > INT_MAX) throw invalid_argument("结果越界"); // @32
        return (int) (sum + term); // @33
    }
};
%%
auto x=in.line();
in.check(x.size()<=128,"最多 128 个字符");
return s.calculate(x);
