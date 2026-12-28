class Solution {
public:
    string multiply(const string& a, const string& b) { // @5
        int m = int(a.size()), n = int(b.size()); // @6
        if (a == "0" || b == "0") { // @7
            return "0"; // @8
        }
        string out(m + n, '0'); // @10
        int carry = 0; // @11
        for (int k = 0; k < m + n - 1; k++) { // @12
            int total = carry; // @13
            int lo = max(0, k - n + 1); // @14
            int hi = min(k, m - 1); // @15
            for (int i = lo; i <= hi; i++) { // @16
                int x = a[m - 1 - i] - '0'; // @17
                int y = b[n - 1 - (k - i)] - '0'; // @18
                total += x * y; // @19
            }
            out[m + n - 1 - k] = (char) ('0' + total % 10); // @21
            carry = total / 10; // @22
        }
        out[0] = (char) ('0' + carry); // @24
        int start = carry == 0 ? 1 : 0; // @25
        return out.substr(start); // @26
    }
};
%%
auto x=in.line(), y=in.line();
for(const auto& a:{x,y}) in.check(!a.empty() && a.size()<=200 && (a.size()==1||a[0]!='0') && a.find_first_not_of("0123456789")==string::npos,"数字格式无效");
return s.multiply(x,y);
