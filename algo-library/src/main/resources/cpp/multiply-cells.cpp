class Solution {
public:
    string multiply(const string& x, const string& y) { // @5
        int m = int(x.size()), n = int(y.size()); // @6
        vector<int> digits(m+n); // @7
        if (x == "0" || y == "0") { // @8
            return "0"; // @9
        }
        for (int i = m - 1; i >= 0; i--) { // @11
            int a = x[i] - '0'; // @12
            for (int j = n - 1; j >= 0; j--) { // @13
                int pos = i + j + 1; // @14
                digits[pos] += a * (y[j] - '0'); // @15
            }
        }
        for (int i = m+n-1; i > 0; i--) { // @18
            int carry = digits[i] / 10; // @19
            digits[i-1] += carry; // @20
            digits[i] %= 10; // @21
        }
        string out; // @23
        int start = digits[0] == 0 ? 1 : 0; // @24
        for (int i = start; i < int(digits.size()); i++) out.push_back((char)('0' + digits[i])); // @25
        return out; // @26
    }
};
%%
auto x=in.line(), y=in.line();
for(const auto& a:{x,y}) in.check(!a.empty() && a.size()<=200 && (a.size()==1||a[0]!='0') && a.find_first_not_of("0123456789")==string::npos,"数字格式无效");
return s.multiply(x,y);
