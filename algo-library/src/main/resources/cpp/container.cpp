class Solution {
public:
    long long maxArea(const vector<int>& h) { // @5 用 long long 保存面积，避免两个较大的 int 相乘时溢出
        int l = 0, r = int(h.size()) - 1; // @6
        long long best = 0; // @7
        while (l < r) { // @8
            int height = min(h[l], h[r]); // @9
            long long area = 1LL * (r - l) * height; // @10
            best = max(best, area); // @11
            if (h[l] <= h[r]) ++l; else --r; // @12
        }
        return best; // @14
    }
};
%%
auto a = in.ints();
for (int x : a) in.check(x >= 0, "高度应非负");
return s.maxArea(a);
