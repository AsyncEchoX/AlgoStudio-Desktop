class Solution {
public:
    int strongPasswordChecker(const string& password) { // @5
        int n = int(password.size()); // @6
        bool lower = false; // @7
        bool upper = false; // @8
        bool digit = false; // @9
        for (int i = 0; i < n; ++i) { // @10
            char c = password[i]; // @11
            lower = lower || ('a' <= c && c <= 'z'); // @12
            upper = upper || ('A' <= c && c <= 'Z'); // @13
            digit = digit || ('0' <= c && c <= '9'); // @14
        }
        int missing = !lower + !upper + !digit; // @16
        if (n < 6) { // @17
            return max(6 - n, missing); // @18
        }
        int remove = max(n - 20, 0); // @20
        int replace = 0; // @21
        int one = 0; // @22
        int two = 0; // @23
        int i = 0; // @24
        while (i < n) { // @25
            int end = i + 1; // @26
            while (end < n && password[end] == password[i]) { // @27
                ++end; // @28
            }
            int width = end - i; // @30
            if (width >= 3) { // @31
                replace += width / 3; // @32
                if (width % 3 == 0) { // @33
                    ++one; // @34
                }
                if (width % 3 == 1) { // @36
                    ++two; // @37
                }
            }
            i = end; // @40
        }
        int use = min(remove, one); // @42
        replace -= use; // @43
        int rest = remove - use; // @44
        use = min(rest / 2, two); // @45
        replace -= use; // @46
        rest -= 2 * use; // @47
        replace = max(0, replace - rest / 3); // @48
        return remove + max(missing, replace); // @49
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,50);
for(char ch:a) in.check(string("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.!").find(ch)!=string::npos,"请检查字符串字符。");
return s.strongPasswordChecker(a);
