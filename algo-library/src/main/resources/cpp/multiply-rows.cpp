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
            int carry = 0; // @13
            for (int j = n - 1; j >= 0; j--) { // @14
                int pos = i + j + 1; // @15
                int value = a * (y[j] - '0') + digits[pos] + carry; // @16
                digits[pos] = value % 10; // @17
                carry = value / 10; // @18
            }
            digits[i] = carry; // @20
        }
        string out; // @22
        int start = digits[0] == 0 ? 1 : 0; // @23
        for (int i = start; i < int(digits.size()); i++) out.push_back((char)('0' + digits[i])); // @24
        return out; // @25
    }
};
%%
auto x=in.line(), y=in.line();
for(const auto& a:{x,y}) in.check(!a.empty() && a.size()<=200 && (a.size()==1||a[0]!='0') && a.find_first_not_of("0123456789")==string::npos,"数字格式无效");
return s.multiply(x,y);
