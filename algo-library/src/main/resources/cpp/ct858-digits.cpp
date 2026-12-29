class Solution {
public:
    int preimageSizeFZF(int k) { // @5
        long long target = k; // @6
        long long weight = 1; // @7
        while (weight * 5 + 1 <= target) { // @8
            weight = weight * 5 + 1; // @9
        }
        while (weight > 0) { // @11
            long long digit = target / weight; // @12
            if (digit >= 5) { // @13
                return 0; // @14
            }
            target %= weight; // @16
            weight = (weight - 1) / 5; // @17
        }
        return 5; // @19
    }
};
%%
int a=in.range(in.num(),0,1000000000);
return s.preimageSizeFZF(a);
