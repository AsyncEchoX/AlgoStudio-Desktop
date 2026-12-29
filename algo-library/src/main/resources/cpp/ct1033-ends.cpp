class Solution {
public:
    string reverseOnlyLetters(string s) { // @5
        int n = int(s.size()); // @6
        string a = s; // @7
        int l = 0; // @8
        int r = n - 1; // @9
        while (l < r) { // @10
            bool left = (a[l] >= 'A' && a[l] <= 'Z') || (a[l] >= 'a' && a[l] <= 'z'); // @11
            bool right = (a[r] >= 'A' && a[r] <= 'Z') || (a[r] >= 'a' && a[r] <= 'z'); // @12
            if (!left) { // @13
                l += 1; // @14
            }
            else { // @16
                if (!right) { // @17
                    r -= 1; // @18
                }
                else { // @20
                    char temp = a[l]; // @21
                    a[l] = a[r]; // @22
                    a[r] = temp; // @23
                    l += 1; // @24
                    r -= 1; // @25
                }
            }
        }
        return a; // @29
    }
};
%%
auto t=in.line();
in.check(regex_match(t,regex("[!#-z]{1,64}")),"文本无效。");
return s.reverseOnlyLetters(t);
