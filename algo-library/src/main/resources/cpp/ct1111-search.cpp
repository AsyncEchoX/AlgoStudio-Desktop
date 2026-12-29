class Solution {
public:
    string breakPalindrome(const string& palindrome) { // @5
        int n = int(palindrome.size()); // @6
        string letters = "abcdefghijklmnopqrstuvwxyz"; // @7
        string best = ""; // @8
        for (int i = 0; i < n; ++i) { // @9
            int mirror = n - 1 - i; // @10
            if (i != mirror) { // @11
                for (int j = 0; j < 26; ++j) { // @12
                    char ch = letters[j]; // @13
                    if (ch != palindrome[i]) { // @14
                        string candidate = palindrome.substr(0, i) + ch + palindrome.substr(i + 1); // @15
                        if (best.empty() || candidate < best) { // @16
                            best = candidate; // @17
                        }
                    }
                }
            }
        }
        return best; // @23
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,48);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
in.check(equal(a.begin(),a.end(),a.rbegin()),"需要回文串。");
return s.breakPalindrome(a);
