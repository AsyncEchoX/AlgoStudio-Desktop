class Solution {
public:
    bool isPalindrome(int x) { // @5
        if (x < 0 || x != 0 && x % 10 == 0) { // @6
            return false; // @7
        }
        int suffix = 0; // @9
        while (x > suffix) { // @10
            suffix = suffix * 10 + x % 10; // @11
            x /= 10; // @12
        }
        return x == suffix || x == suffix / 10; // @14
    }
};
%%
auto x = in.num();
return s.isPalindrome(x);
