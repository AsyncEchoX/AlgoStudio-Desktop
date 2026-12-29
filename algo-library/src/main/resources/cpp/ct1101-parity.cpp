class Solution {
public:
    vector<int> beautifulArray(int n) { // @5
        vector<int> ans(1); // @6
        ans[0] = 1; // @7
        int size = 1; // @8
        while (size < n) { // @9
            vector<int> next(min(n, 2 * size)); // @10
            int at = 0; // @11
            for (int group = 1; group >= 0; --group) { // @12
                for (int i = 0; i < size; ++i) { // @13
                    int x = 2 * ans[i] - group; // @14
                    if (x <= n) { // @15
                        next[at] = x; // @16
                        ++at; // @17
                    }
                }
            }
            ans = next; // @21
            size = at; // @22
        }
        return ans; // @24
    }
};
%%
int a=in.range(in.num(),1,100);
return s.beautifulArray(a);
