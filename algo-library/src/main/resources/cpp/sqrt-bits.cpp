class Solution {
public:
    int mySqrt(int x) { // @5
        int root = 0; // @6
        for (int bit = 1 << 15; bit > 0; bit >>= 1) { // @7
            int trial = root | bit; // @8
            long long square = 1LL*trial*trial; // @9
            if (square <= x) { // @10
                root = trial; // @11
            }
        }
        return root; // @14
    }
};
%%
return s.mySqrt(in.range(in.num(),0,INT_MAX));
