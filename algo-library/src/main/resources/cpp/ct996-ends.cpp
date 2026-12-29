class Solution {
public:
    int numWays(int n, int k) { // @5
        int single = k; // @6
        int pair = 0; // @7
        for (int i = 2; i <= n; ++i) { // @8
            int changed = (single + pair) * (k - 1); // @9
            pair = single; // @10
            single = changed; // @11
        }
        return single + pair; // @13
    }
};
%%
int a=in.range(in.num(),1,10);
int b=in.range(in.num(),1,8);
return s.numWays(a, b);
