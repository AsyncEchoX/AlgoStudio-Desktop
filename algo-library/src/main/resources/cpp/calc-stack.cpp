class Solution {
public:
    int i; // @5
    int calculate(const string& s) { // @6
        i = 0; // @7
        vector<long long> st; // @8
        char op = '+'; // @9
        while (true) { // @10
            long long num = number(s); // @11
            long long value = num; // @12
            if (op == '-') { // @13
                value = -num; // @14
            } else if (op == '*' || op == '/') { // @15
                if (op == '/' && num == 0) throw invalid_argument("除数不能为 0"); // @16
                long long prev = st.back(); st.pop_back(); // @17
                value = op == '*' ? prev * num : prev / num; // @18
            }
            if (value < INT_MIN || value > INT_MAX) throw invalid_argument("中间项越界"); // @20
            st.push_back(value); // @21
            skip(s); // @22
            if (i == int(s.size())) { // @23
                break; // @24
            }
            op = s[i++]; // @26
            if (op != '+' && op != '-' && op != '*' && op != '/') throw invalid_argument("需要运算符"); // @27
        }
        long long sum = 0; // @29
        for (long long item : st) { // @30
            sum += item; // @31
        }
        if (sum < INT_MIN || sum > INT_MAX) throw invalid_argument("结果越界"); // @33
        return (int) sum; // @34
    }
    void skip(const string& s) { // @36
        while (i < int(s.size()) && s[i] == ' ') { // @37
            i++; // @38
        }
    }
    long long number(const string& s) { // @41
        skip(s); // @42
        if (i == int(s.size()) || s[i] < '0' || s[i] > '9') throw invalid_argument("此处需要数字"); // @43
        long long num = 0; // @44
        while (i < int(s.size()) && s[i] >= '0' && s[i] <= '9') { // @45
            num = num * 10 + s[i++] - '0'; // @46
            if (num > INT_MAX) throw invalid_argument("数值过大"); // @47
        }
        return num; // @49
    }
};
%%
auto x=in.line();
in.check(x.size()<=128,"最多 128 个字符");
return s.calculate(x);
