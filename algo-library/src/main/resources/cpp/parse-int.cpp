class Solution {
public:
    int myAtoi(const string& s) { // @5
        int n = int(s.size()), i = 0; // @6
        while (i < n && s[i] == ' ') { // @7
            i++; // @8
        }
        int sign = 1; // @10
        if (i < n && (s[i] == '+' || s[i] == '-')) { // @11
            sign = s[i] == '-' ? -1 : 1; // @12
            i++; // @13
        }
        long long limit = sign < 0 ? 2147483648LL : 2147483647LL; // @15
        long long value = 0; // @16
        while (i < n && s[i] >= '0' && s[i] <= '9') { // @17
            int digit = s[i] - '0'; // @18
            if (value > limit / 10 || (value == limit / 10 && digit > limit % 10)) { // @19
                return (int) (sign * limit); // @20
            }
            value = value * 10 + digit; // @22
            i++; // @23
        }
        return (int) (sign * value); // @25
    }
};
%%
auto x=in.line();
in.check(x.size()<=200 && all_of(x.begin(),x.end(),[](unsigned char ch){return ch>=32 && ch<=126;}),"请输入最多 200 个 ASCII 字符");
return s.myAtoi(x);
