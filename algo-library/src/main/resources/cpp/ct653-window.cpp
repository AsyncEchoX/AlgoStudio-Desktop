class Solution {
public:
    int numRollsToTarget(int n, int k, int target) { // @5
        int mod = 1000000007; // @6
        vector<int> prev(target + 1); // @7
        prev[0] = 1; // @8
        for (int dice = 1; dice <= n; ++dice) { // @9
            vector<int> next(target + 1); // @10
            long long window = 0; // @11
            for (int s = 1; s <= target; ++s) { // @12
                window += prev[s - 1]; // @13
                if (s > k) { // @14
                    window -= prev[s - k - 1]; // @15
                }
                window = (window + mod) % mod; // @17
                next[s] = int(window); // @18
            }
            prev.swap(next); // @20
        }
        return prev[target]; // @22
    }
};
%%
int a=in.range(in.num(),1,20);
int b=in.range(in.num(),1,30);
int c=in.range(in.num(),1,50);
return s.numRollsToTarget(a, b, c);
