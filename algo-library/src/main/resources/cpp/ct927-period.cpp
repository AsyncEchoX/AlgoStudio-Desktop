class Solution {
public:
    int clumsy(int n) { // @5
        int base[] = {0,1,2,6,7}; // @6
        if (n<=4) { // @7
            return base[n]; // @8
        }
        int r = n%4; // @10
        int delta[] = {1,2,2,-1}; // @11
        return n+delta[r]; // @12
    }
};
%%
return s.clumsy(in.range(in.num(),1,100));
