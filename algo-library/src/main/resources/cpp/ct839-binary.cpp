class Solution {
public:
    int firstBadVersion(int n, int bad) { // @5
        int lo = 1; // @6
        int hi = n; // @7
        while (lo < hi) { // @8
            int mid = lo + (hi - lo) / 2; // @9
            bool failed = mid >= bad; // @10
            if (failed) { // @11
                hi = mid; // @12
            }
            else { // @14
                lo = mid + 1; // @15
            }
        }
        return lo; // @18
    }
};
%%
int n=in.range(in.num(),1,2147483647);
int bad=in.range(in.num(),1,n);
return s.firstBadVersion(n,bad);
