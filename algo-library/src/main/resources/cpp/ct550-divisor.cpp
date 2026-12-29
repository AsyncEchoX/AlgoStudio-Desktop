class Solution {
public:
    bool isPowerOfThree(int n) { // @5
        if (n <= 0) { // @6
            return false; // @7
        }
        int limit = 1162261467; // @9
        int rest = limit % n; // @10
        return rest == 0; // @11
    }
};
%%
return s.isPowerOfThree(in.num());
