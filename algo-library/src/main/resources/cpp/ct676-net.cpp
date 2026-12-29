class Solution {
public:
    int numWaterBottles(int n,int k) { // @5
        int total = n; // @6
        int cost = k-1; // @7
        int extra = (n-1)/cost; // @8
        total += extra; // @9
        return total; // @10
    }
};
%%
int n=in.range(in.num(),1,100);
int k=in.range(in.num(),2,100);
return s.numWaterBottles(n,k);
