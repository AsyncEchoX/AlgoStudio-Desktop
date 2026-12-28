class Solution {
public:
    string addStrings(const string& a, const string& b) { // @5
        int i = int(a.size()) - 1, j = int(b.size()) - 1; // @6
        int carry = 0; // @7
        string out; // @8
        while (i >= 0 || j >= 0 || carry != 0) { // @9
            int x = i >= 0 ? a[i--] - '0' : 0; // @10
            int y = j >= 0 ? b[j--] - '0' : 0; // @11
            int sum = x + y + carry; // @12
            out.push_back(char('0' + sum % 10)); // @13
            carry = sum / 10; // @14
        }
        reverse(out.begin(), out.end()); // @16
        return out; // @17
    }
};
%%
auto a = in.line(), b = in.line();
for (auto& x : {a,b}) in.check(!x.empty() && x.size()<=120 && (x.size()==1 || x[0]!='0') && x.find_first_not_of("0123456789")==string::npos, "输入需要合法十进制整数");
return s.addStrings(a,b);
