class Solution {
public:
    int bulbSwitch(int n) { // @5
        int lo = 0, hi = min(n + 1, 31623); // @6
        while (lo + 1 < hi) { // @7
            int mid = (lo + hi) / 2; // @8
            if (mid * mid <= n) { // @9
                lo = mid; // @10
            } else { // @11
                hi = mid; // @12
            }
        }
        return lo; // @15
    }
};
%%
return s.bulbSwitch(in.range(in.num(),0,1000000000));
