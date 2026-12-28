class Solution {
public:
    string addStrings(const string& a, const string& b) { // @5
        int n = max(int(a.size()), int(b.size())); // @6
        string x = string(n-a.size(),'0') + a; // @7
        string y = string(n-b.size(),'0') + b; // @8
        string digits(n+1, '0'); // @9
        int carry = 0; // @10
        for (int i = n - 1; i >= 0; i--) { // @11
            int sum = x[i] - '0' + y[i] - '0' + carry; // @12
            digits[i + 1] = (char)('0' + sum % 10); // @13
            carry = sum / 10; // @14
        }
        digits[0] = (char)('0' + carry); // @16
        return digits.substr(1-carry); // @17
    }
};
%%
auto a = in.line(), b = in.line();
for (auto& x : {a,b}) in.check(!x.empty() && x.size()<=120 && (x.size()==1 || x[0]!='0') && x.find_first_not_of("0123456789")==string::npos, "输入需要合法十进制整数");
return s.addStrings(a,b);
