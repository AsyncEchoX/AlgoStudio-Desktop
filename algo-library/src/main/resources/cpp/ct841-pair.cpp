class Solution {
public:
    int numOfWays(int n) { // @5
        int mod = 1000000007; // @6
        long long same = 6; // @7
        long long diff = 6; // @8
        for (int i = 1; i < n; ++i) { // @9
            long long x = (3 * same + 2 * diff) % mod; // @10
            long long y = (2 * same + 2 * diff) % mod; // @11
            same = x; // @12
            diff = y; // @13
        }
        return int((same + diff) % mod); // @15
    }
};
%%
int a=in.range(in.num(),1,5000);
return s.numOfWays(a);
