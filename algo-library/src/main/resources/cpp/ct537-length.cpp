class Solution {
public:
    int consecutiveNumbersSum(int n) { // @5
        int ways = 0; // @6
        int k = 1; // @7
        while (k * (k + 1) <= 2 * n) { // @8
            int rest = n - k * (k - 1) / 2; // @9
            if (rest % k == 0) { // @10
                ++ways; // @11
            }
            ++k; // @13
        }
        return ways; // @15
    }
};
%%
return s.consecutiveNumbersSum(in.range(in.num(),1,1000000));
