class Solution {
public:
    int countOdds(int low, int high) { // @5
        int size=high-low+1; // @6
        int total=size/2; // @7
        if (size%2==1 && low%2==1) { // @8
            total++; // @9
        }
        return total; // @11
    }
};
%%
int low=in.range(in.num(),0,1000000000); return s.countOdds(low,in.range(in.num(),low,1000000000));
