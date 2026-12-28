class Solution {
public:
    int maxSubArray(vector<int>& a) { // @5
        int sum = 0, low = 0, best = a[0]; // @6
        for (int i = 0; i < int(a.size()); i++) { // @7
            sum += a[i]; // @8
            best = max(best, sum - low); // @9
            low = min(low, sum); // @10
        }
        return best; // @12
    }
};
%%
auto a = in.ints();
in.check(!a.empty() && a.size() <= 80, "请输入 1～80 个整数");
for (int x : a) in.range(x, -10000000, 10000000);
return s.maxSubArray(a);
