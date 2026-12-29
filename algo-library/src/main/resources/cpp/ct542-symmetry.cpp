class Solution {
public:
    double nthPersonGetsNthSeat(int n) { // @5
        bool single = n == 1; // @6
        double p = single ? 1.0 : 0.5; // @7
        return p; // @8
    }
};
%%
return s.nthPersonGetsNthSeat(in.range(in.num(),1,120));
