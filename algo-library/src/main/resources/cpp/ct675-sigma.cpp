class Solution {
public:
    bool checkPerfectNumber(int num) { // @5
        int rest = num; // @6
        long long sigma = 1; // @7
        for (int p = 2; p * p <= num; ++p) { // @8
            if (rest % p == 0) { // @9
                long long power = 1; // @10
                long long part = 1; // @11
                while (rest % p == 0) { // @12
                    rest /= p; // @13
                    power *= p; // @14
                    part += power; // @15
                }
                sigma *= part; // @17
            }
        }
        if (rest > 1) { // @20
            sigma *= rest + 1; // @21
        }
        return sigma == 2 * num; // @23
    }
};
%%
return s.checkPerfectNumber(in.range(in.num(),1,10000000));
