class Solution {
public:
    int firstBadVersion(int n, int bad) { // @5
        int step = 1; // @6
        while (step <= n / 2) { // @7
            step *= 2; // @8
        }
        int good = 0; // @10
        while (step > 0) { // @11
            if (step <= n - good) { // @12
                int pos = good + step; // @13
                bool failed = pos >= bad; // @14
                if (failed == false) { // @15
                    good = pos; // @16
                }
            }
            step = step / 2; // @19
        }
        return good + 1; // @21
    }
};
%%
int n=in.range(in.num(),1,2147483647);
int bad=in.range(in.num(),1,n);
return s.firstBadVersion(n,bad);
