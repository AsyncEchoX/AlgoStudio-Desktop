class Solution {
public:
    bool isPowerOfFour(int n) { // @5
        bool positive = n > 0; // @6
        if (positive == false) { // @7
            return false; // @8
        }
        int rest = n & (n - 1); // @10
        if (rest != 0) { // @11
            return false; // @12
        }
        int mask = 0x55555555; // @14
        return (n & mask) != 0; // @15
    }
};
%%
int x=in.num();
return s.isPowerOfFour(x);
