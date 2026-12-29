class Solution {
public:
    bool isPowerOfFour(int n) { // @5
        bool positive = n > 0; // @6
        if (positive == false) { // @7
            return false; // @8
        }
        while (n % 4 == 0) { // @10
            n = n / 4; // @11
        }
        return n == 1; // @13
    }
};
%%
int x=in.num();
return s.isPowerOfFour(x);
