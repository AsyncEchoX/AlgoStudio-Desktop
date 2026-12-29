class Solution {
public:
    int countOdds(int low, int high) { // @5
        int through=(high+1)/2; // @6
        int before=low/2; // @7
        return through-before; // @8
    }
};
%%
int low=in.range(in.num(),0,1000000000); return s.countOdds(low,in.range(in.num(),low,1000000000));
