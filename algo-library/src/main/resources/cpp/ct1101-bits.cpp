class Solution {
public:
    vector<int> beautifulArray(int n) { // @5
        int limit = 1; // @6
        int width = 0; // @7
        while (limit < n) { // @8
            limit *= 2; // @9
            ++width; // @10
        }
        vector<int> ans(n); // @12
        int at = 0; // @13
        for (int i = 0; i < limit; ++i) { // @14
            int x = 0; // @15
            for (int b = 0; b < width; ++b) { // @16
                x = 2 * x + ((i >> b) & 1); // @17
            }
            if (x < n) { // @19
                ans[at] = x + 1; // @20
                ++at; // @21
            }
        }
        return ans; // @24
    }
};
%%
int a=in.range(in.num(),1,100);
return s.beautifulArray(a);
