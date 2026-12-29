class Solution {
public:
    int maximumSum(vector<int>& arr) { // @5
        int keep = arr[0]; // @6
        int flex = keep; // @7
        int best = flex; // @8
        for (int i = 1; i < int(arr.size()); ++i) { // @9
            int x = arr[i]; // @10
            flex = max(keep, max(x, flex + x)); // @11
            keep = max(x, keep + x); // @12
            best = max(best, flex); // @13
        }
        return best; // @15
    }
};
%%
auto a = in.ints();
in.check(int(a.size()) >= 1 && int(a.size()) <= 64, "请输入 1 至 64 个整数。");
for (int x : a) in.range(x, -10000, 10000);
return s.maximumSum(a);
