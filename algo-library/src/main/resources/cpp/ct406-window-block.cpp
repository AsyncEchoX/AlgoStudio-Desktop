class Solution {
public:
    vector<int> maxSlidingWindow(const vector<int>& a, int k) { // @5
        int n = int(a.size()); // @6
        vector<int> pre(n); // @7
        vector<int> suf(n); // @8
        vector<int> ans(n-k+1); // @9
        for (int i = 0; i < n; i++) { // @10
            pre[i] = i % k == 0 ? a[i] : max(pre[i-1], a[i]); // @11
        }
        for (int i = n - 1; i >= 0; i--) { // @13
            suf[i] = i == n-1 || (i+1) % k == 0 ? a[i] : max(suf[i+1], a[i]); // @14
        }
        for (int i = 0; i < int(ans.size()); i++) { // @16
            int j = i + k - 1; // @17
            ans[i] = max(suf[i], pre[j]); // @18
        }
        return ans; // @20
    }
};
%%
auto a = in.ints();
in.check(!a.empty(), "数组必须非空");
int k = in.range(in.num(), 1, int(a.size()));
return s.maxSlidingWindow(a, k);
