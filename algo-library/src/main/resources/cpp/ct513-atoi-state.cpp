class Solution {
public:
    int myAtoi(const string& s) { // @5
        const int next[4][4] = {{0,1,2,3}, {3,3,2,3}, {3,3,2,3}, {3,3,3,3}}; // @6
        int state = 0, sign = 1; // @7
        long long magnitude = 0; // @8
        for (int i = 0; i < int(s.size()); i++) { // @9
            char c = s[i]; // @10
            int kind = c == ' ' ? 0 : c == '+' || c == '-' ? 1 : c >= '0' && c <= '9' ? 2 : 3; // @11
            state = next[state][kind]; // @12
            if (state == 3) { // @13
                break; // @14
            }
            if (state == 1) { // @16
                sign = c == '-' ? -1 : 1; // @17
            } else if (state == 2) { // @18
                int digit = c - '0'; // @19
                long long limit = sign < 0 ? 2147483648LL : 2147483647LL; // @20
                if (magnitude > (limit - digit) / 10) { // @21
                    return sign < 0 ? INT_MIN : INT_MAX; // @22
                }
                magnitude = magnitude * 10 + digit; // @24
            }
        }
        return (int) (sign * magnitude); // @27
    }
};
%%
auto x=in.line();
in.check(x.size()<=200 && all_of(x.begin(),x.end(),[](unsigned char ch){return ch>=32 && ch<=126;}),"请输入最多 200 个 ASCII 字符");
return s.myAtoi(x);
