class Solution {
public:
    int numWaterBottles(int n,int k) { // @5
        int total = n; // @6
        int empty = n; // @7
        while (empty >= k) { // @8
            int fresh = empty/k; // @9
            total += fresh; // @10
            empty = empty%k + fresh; // @11
        }
        return total; // @13
    }
};
%%
int n=in.range(in.num(),1,100);
int k=in.range(in.num(),2,100);
return s.numWaterBottles(n,k);
