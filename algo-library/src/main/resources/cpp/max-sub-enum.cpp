class Solution {
public:
    int maxSubArray(vector<int>& a) { // @5
        int best = a[0]; // @6
        for (int i = 0; i < int(a.size()); i++) { // @7
            int sum = 0; // @8
            for (int j = i; j < int(a.size()); j++) { // @9
                sum += a[j]; // @10
                best = max(best, sum); // @11
            }
        }
        return best; // @14
    }
};
%%
auto a = in.ints();
in.check(!a.empty() && a.size() <= 80, "请输入 1～80 个整数");
for (int x : a) in.range(x, -10000000, 10000000);
return s.maxSubArray(a);
