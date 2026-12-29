class Solution {
public:
    bool checkPerfectNumber(int num) { // @5
        long long sum = 1; // @6
        if (num == 1) { // @7
            return false; // @8
        }
        for (int d = 2; d * d <= num; ++d) { // @10
            if (num % d == 0) { // @11
                int other = num / d; // @12
                sum += d; // @13
                if (other != d) { // @14
                    sum += other; // @15
                }
            }
        }
        return sum == num; // @19
    }
};
%%
return s.checkPerfectNumber(in.range(in.num(),1,10000000));
