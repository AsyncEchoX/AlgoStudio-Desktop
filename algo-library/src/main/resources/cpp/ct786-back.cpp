class Solution {
public:
    int brokenCalc(int startValue, int target) { // @5
        int steps = 0; // @6
        while (target > startValue) { // @7
            if (target % 2 == 0) { // @8
                target /= 2; // @9
            } else { // @10
                ++target; // @11
            }
            ++steps; // @13
        }
        return steps + startValue - target; // @15
    }
};
%%
int a=in.range(in.num(),1,1000000000);
int b=in.range(in.num(),1,1000000000);
return s.brokenCalc(a, b);
