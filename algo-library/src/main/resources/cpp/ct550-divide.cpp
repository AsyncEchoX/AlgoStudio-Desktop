class Solution {
public:
    bool isPowerOfThree(int n) { // @5
        if (n <= 0) { // @6
            return false; // @7
        }
        while (n % 3 == 0) { // @9
            n /= 3; // @10
        }
        return n == 1; // @12
    }
};
%%
return s.isPowerOfThree(in.num());
