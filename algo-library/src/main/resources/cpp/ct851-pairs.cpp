class Solution {
public:
    int maxAbsValExpr(const vector<int>& arr1, const vector<int>& arr2) { // @5
        int n = int(arr1.size()); // @6
        int best = 0; // @7
        for (int i = 0; i < n - 1; ++i) { // @8
            for (int j = i + 1; j < n; ++j) { // @9
                int a = abs(arr1[i] - arr1[j]); // @10
                int b = abs(arr2[i] - arr2[j]); // @11
                int score = a + b + j - i; // @12
                best = max(best, score); // @13
            }
        }
        return best; // @16
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),2,64);
for(int z:a) in.range(z,-1000000,1000000);
auto b=in.ints(); in.range(int(b.size()),2,64);
for(int z:b) in.range(z,-1000000,1000000);
in.check(a.size()==b.size(),"数组必须等长。");
return s.maxAbsValExpr(a, b);
