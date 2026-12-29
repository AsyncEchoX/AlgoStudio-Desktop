class Solution {
public:
    int bulbSwitch(int n) { // @5
        int r = int(sqrt(n)); // @6
        if (r * r > n) { // @7
            r--; // @8
        }
        if ((r + 1) * (r + 1) <= n) { // @10
            r++; // @11
        }
        return r; // @13
    }
};
%%
return s.bulbSwitch(in.range(in.num(),0,1000000000));
