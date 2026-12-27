class Solution {
public:
    long long sum(const vector<int>& a, int left, int right) { // @5
        vector<long long> sum(a.size() + 1); // @6
        for (int i = 0; i < int(a.size()); ++i) { // @7
            sum[i + 1] = sum[i] + a[i]; // @8
        }
        return sum[right] - sum[left]; // @10
    }
};
%%
auto a = in.ints();
auto p = in.ints();
in.check(p.size() == 2 && 0 <= p[0] && p[0] <= p[1] && p[1] <= int(a.size()), "请检查左右端点");
return s.sum(a, p[0], p[1]);
