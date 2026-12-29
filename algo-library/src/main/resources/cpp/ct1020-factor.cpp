class Solution {
public:
    int minSteps(int n) { // @5
        int rest = n; // @6
        int total = 0; // @7
        int d = 2; // @8
        while (d * d <= rest) { // @9
            while (rest % d == 0) { // @10
                total += d; // @11
                rest /= d; // @12
            }
            ++d; // @14
        }
        if (rest > 1) { // @16
            total += rest; // @17
        }
        return total; // @19
    }
};
%%
int a=in.range(in.num(),1,1000);
return s.minSteps(a);
