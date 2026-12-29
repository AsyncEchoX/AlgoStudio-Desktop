class Solution {
public:
    string breakPalindrome(const string& palindrome) { // @5
        int n = int(palindrome.size()); // @6
        if (n == 1) { // @7
            return ""; // @8
        }
        string chars = palindrome; // @10
        int half = n / 2; // @11
        for (int i = 0; i < half; ++i) { // @12
            if (chars[i] != 'a') { // @13
                chars[i] = 'a'; // @14
                return chars; // @15
            }
        }
        chars[n - 1] = 'b'; // @18
        return chars; // @19
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,48);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
in.check(equal(a.begin(),a.end(),a.rbegin()),"需要回文串。");
return s.breakPalindrome(a);
