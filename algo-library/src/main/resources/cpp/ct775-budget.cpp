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
        vector<int> dp(remove + 1); // @21
        int i = 0; // @22
        while (i < n) { // @23
            int end = i + 1; // @24
            while (end < n && password[end] == password[i]) { // @25
                ++end; // @26
            }
            int width = end - i; // @28
            if (width >= 3) { // @29
                for (int b = remove; b >= 0; --b) { // @30
                    int best = n; // @31
                    for (int d = 0; d <= min(b, width - 2); ++d) { // @32
                        int cost = (width - d) / 3; // @33
                        best = min(best, dp[b - d] + cost); // @34
                    }
                    dp[b] = best; // @36
                }
            }
            i = end; // @39
        }
        return remove + max(missing, dp[remove]); // @41
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,50);
for(char ch:a) in.check(string("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.!").find(ch)!=string::npos,"请检查字符串字符。");
return s.strongPasswordChecker(a);
