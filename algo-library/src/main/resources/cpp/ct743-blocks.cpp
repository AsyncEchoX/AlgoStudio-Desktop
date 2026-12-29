class Solution {
public:
    vector<int> countBits(int n) { // @5
        vector<int> ans(n + 1); // @6
        int base = 1; // @7
        while (base <= n) { // @8
            int end = min(n, 2 * base - 1); // @9
            for (int i = base; i <= end; ++i) { // @10
                int low = i - base; // @11
                ans[i] = ans[low] + 1; // @12
            }
            base *= 2; // @14
        }
        return ans; // @16
    }
};
%%
int a=in.range(in.num(),0,96);
return s.countBits(a);
