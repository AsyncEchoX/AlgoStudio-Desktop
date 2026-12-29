class Solution {
public:
    int arrangeCoins(int n) { // @5
        long long disc=8LL*n+1; // @6
        long long k=(sqrt(double(disc))-1)/2; // @7
        long long need=k*(k+1)/2; // @8
        if (need>n) { // @9
            k--; // @10
        } else if (need+k+1<=n) { // @11
            k++; // @12
        }
        return int(k); // @14
    }
};
%%
return s.arrangeCoins(in.range(in.num(),1,2147483647));
