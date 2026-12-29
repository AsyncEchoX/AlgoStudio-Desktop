class Solution {
public:
    int maximumSum(vector<int>& arr) { // @5
        int n = int(arr.size()); // @6
        vector<int> left(n); // @7
        vector<int> right(n); // @8
        left[0] = arr[0]; // @9
        int best = left[0]; // @10
        for (int i = 1; i < n; ++i) { // @11
            left[i] = arr[i] + max(0, left[i - 1]); // @12
            best = max(best, left[i]); // @13
        }
        right[n - 1] = arr[n - 1]; // @15
        for (int i = n - 2; i >= 0; --i) { // @16
            right[i] = arr[i] + max(0, right[i + 1]); // @17
        }
        for (int i = 1; i < n - 1; ++i) { // @19
            int joined = left[i - 1] + right[i + 1]; // @20
            best = max(best, joined); // @21
        }
        return best; // @23
    }
};
%%
auto a = in.ints();
in.check(int(a.size()) >= 1 && int(a.size()) <= 64, "请输入 1 至 64 个整数。");
for (int x : a) in.range(x, -10000, 10000);
return s.maximumSum(a);
