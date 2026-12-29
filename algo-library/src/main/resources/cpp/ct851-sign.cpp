class Solution {
public:
    int maxAbsValExpr(const vector<int>& arr1, const vector<int>& arr2) { // @5
        int n = int(arr1.size()); // @6
        int best = 0; // @7
        for (int p = 0; p < 4; ++p) { // @8
            int x = (p & 1) == 0 ? 1 : -1; // @9
            int y = (p & 2) == 0 ? 1 : -1; // @10
            int lo = x * arr1[0] + y * arr2[0]; // @11
            int hi = lo; // @12
            for (int i = 1; i < n; ++i) { // @13
                int value = x * arr1[i] + y * arr2[i] + i; // @14
                lo = min(lo, value); // @15
                hi = max(hi, value); // @16
            }
            best = max(best, hi - lo); // @18
        }
        return best; // @20
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),2,64);
for(int z:a) in.range(z,-1000000,1000000);
auto b=in.ints(); in.range(int(b.size()),2,64);
for(int z:b) in.range(z,-1000000,1000000);
in.check(a.size()==b.size(),"数组必须等长。");
return s.maxAbsValExpr(a, b);
