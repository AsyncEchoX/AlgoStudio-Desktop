class Solution {
public:
    vector<int> constructArray(int n, int k) { // @5
        vector<int> out(n); // @6
        int left = 1; // @7
        int right = k + 1; // @8
        for (int i = 0; i < k + 1; ++i) { // @9
            if (i % 2 == 0) { // @10
                out[i] = left; // @11
                left += 1; // @12
            }
            else { // @14
                out[i] = right; // @15
                right -= 1; // @16
            }
        }
        for (int i = k + 1; i < n; ++i) { // @19
            out[i] = i + 1; // @20
        }
        return out; // @22
    }
};
%%
int n=in.range(in.num(),2,30);
int k=in.range(in.num(),1,29);
in.check(k < n,"不同差值数量必须小于排列长度。");
return s.constructArray(n,k);
