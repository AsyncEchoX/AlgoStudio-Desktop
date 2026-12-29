class Solution {
public:
    vector<int> countBits(int n) { // @5
        vector<int> ans(n + 1); // @6
        for (int i = 1; i <= n; ++i) { // @7
            int half = i >> 1; // @8
            int bit = i & 1; // @9
            ans[i] = ans[half] + bit; // @10
        }
        return ans; // @12
    }
};
%%
int a=in.range(in.num(),0,96);
return s.countBits(a);
