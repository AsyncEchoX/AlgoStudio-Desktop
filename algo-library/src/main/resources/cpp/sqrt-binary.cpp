class Solution {
public:
    int mySqrt(int x) { // @5
        int lo = 0, hi = min(x, 46340); // @6
        while (lo < hi) { // @7
            int mid = lo + (hi - lo + 1) / 2; // @8
            long long square = 1LL*mid*mid; // @9
            if (square <= x) { // @10
                lo = mid; // @11
            } else { // @12
                hi = mid - 1; // @13
            }
        }
        return lo; // @16
    }
};
%%
return s.mySqrt(in.range(in.num(),0,INT_MAX));
