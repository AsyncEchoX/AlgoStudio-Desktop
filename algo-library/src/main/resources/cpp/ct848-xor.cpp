class Solution {
public:
    bool hasAlternatingBits(int n) { // @5
        int shifted = n>>1; // @6
        long long x = n^shifted; // @7
        long long common = x & (x+1); // @8
        return common==0; // @9
    }
};
%%
return s.hasAlternatingBits(in.range(in.num(),1,2147483647));
