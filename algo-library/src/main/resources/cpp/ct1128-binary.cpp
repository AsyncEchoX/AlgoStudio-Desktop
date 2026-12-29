class Solution {
public:
    bool isPerfectSquare(int x) { // @5
        int lo = 1; // @6
        int hi = x; // @7
        while (lo <= hi) { // @8
            int mid = lo + (hi - lo) / 2; // @9
            long long square = 1LL * mid * mid; // @10
            if (square == x) { // @11
                return true; // @12
            }
            if (square < x) { // @14
                lo = mid + 1; // @15
            }
            else { // @17
                hi = mid - 1; // @18
            }
        }
        return false; // @21
    }
};
%%
int x=in.range(in.num(),1,2147483647);
return s.isPerfectSquare(x);
