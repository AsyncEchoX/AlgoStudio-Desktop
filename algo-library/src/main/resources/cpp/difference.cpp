class Solution {
public:
    vector<long long> apply(const vector<int>& a, const vector<vector<int>>& updates) { // @5
        int n = int(a.size()); // @6
        vector<long long> diff(n + 1); // @7
        for (int i = 0; i < n; ++i) { // @8
            diff[i] = 1LL * a[i] - (i == 0 ? 0 : a[i - 1]); // @9 用 1LL 先把左操作数提升为 long long，再减去前一项
        }
        for (const auto& op : updates) { // @11
            int l = op[0], r = op[1], delta = op[2]; // @12
            diff[l] += delta; // @13
            diff[r] -= delta; // @14
        }
        vector<long long> ans(n); // @16
        long long sum = 0; // @17
        for (int i = 0; i < n; ++i) { // @18
            sum += diff[i]; // @19
            ans[i] = sum; // @20
        }
        return ans; // @22
    }
};
%%
auto a = in.ints();
auto ops = in.grid();
for (const auto& op : ops) in.check(op.size() == 3 && op[0] >= 0 && op[0] <= op[1] && op[1] <= int(a.size()), "请检查区间范围");
return s.apply(a, ops);
