class Solution {
public:
    int arrangeCoins(int n) { // @5
        long long lo=0; // @6
        long long hi=1LL+n; // @7
        while (hi-lo>1) { // @8
            long long mid=(lo+hi)/2; // @9
            long long need=mid*(mid+1)/2; // @10
            if (need<=n) { // @11
                lo=mid; // @12
            } else { // @13
                hi=mid; // @14
            }
        }
        return int(lo); // @17
    }
};
%%
return s.arrangeCoins(in.range(in.num(),1,2147483647));
