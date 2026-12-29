class Solution {
public:
    int countNumbersWithUniqueDigits(int n) { // @5
        int total = 1; // @6
        vector<int> fact(n + 1); // @7
        fact[0] = 1; // @8
        for (int i = 1; i <= n; ++i) { // @9
            fact[i] = fact[i - 1] * i; // @10
        }
        for (int mask = 1; mask < 1024; ++mask) { // @12
            int size = popcount(unsigned(mask)); // @13
            if (size <= n) { // @14
                int ways = fact[size]; // @15
                if ((mask & 1) != 0) { // @16
                    ways -= fact[size - 1]; // @17
                }
                total += ways; // @19
            }
        }
        return total; // @22
    }
};
%%
int a=in.range(in.num(),0,8);
return s.countNumbersWithUniqueDigits(a);
