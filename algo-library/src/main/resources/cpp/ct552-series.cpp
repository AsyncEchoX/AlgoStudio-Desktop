class Solution {
public:
    int waysToChange(int n) { // @5
        long long ways = 0; // @6
        for (int r = n; r >= 0; r -= 25) { // @7
            int d = r / 10; // @8
            long long group = (d + 1LL) * (r / 5 + 1 - d); // @9
            ways = (ways + group) % 1000000007; // @10
        }
        return int(ways); // @12
    }
};
%%
return s.waysToChange(in.range(in.num(),0,300));
