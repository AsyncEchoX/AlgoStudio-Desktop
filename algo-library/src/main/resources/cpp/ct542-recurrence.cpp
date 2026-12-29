class Solution {
public:
    double nthPersonGetsNthSeat(int n) { // @5
        vector<double> p(n + 1); // @6
        p[1] = 1.0; // @7
        double sum = 1.0; // @8
        for (int i = 2; i <= n; ++i) { // @9
            p[i] = sum / i; // @10
            sum += p[i]; // @11
        }
        return p[n]; // @13
    }
};
%%
return s.nthPersonGetsNthSeat(in.range(in.num(),1,120));
