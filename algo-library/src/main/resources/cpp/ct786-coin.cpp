class Solution {
public:
    int brokenCalc(int startValue, int target) { // @5
        int steps = 0; // @6
        int peak = startValue; // @7
        int unit = 1; // @8
        while (peak < target) { // @9
            peak *= 2; // @10
            unit *= 2; // @11
            ++steps; // @12
        }
        int gap = peak - target; // @14
        while (unit > 0) { // @15
            int count = gap / unit; // @16
            steps += count; // @17
            gap %= unit; // @18
            unit /= 2; // @19
        }
        return steps; // @21
    }
};
%%
int a=in.range(in.num(),1,1000000000);
int b=in.range(in.num(),1,1000000000);
return s.brokenCalc(a, b);
