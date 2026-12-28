class Solution {
public:
    long long trap(vector<int>& h) { // @5
        int n = int(h.size()); // @6
        vector<int> left(n); // @7
        vector<int> right(n); // @8
        long long water = 0; // @9
        for (int i = 0; i < n; i++) { // @10
            left[i] = i == 0 ? h[i] : max(left[i-1], h[i]); // @11
        }
        for (int i = n-1; i >= 0; i--) { // @13
            right[i] = i == n-1 ? h[i] : max(right[i+1], h[i]); // @14
        }
        for (int i = 0; i < n; i++) { // @16
            int depth = min(left[i], right[i]) - h[i]; // @17
            water += depth; // @18
        }
        return water; // @20
    }
};
%%
auto a = in.ints();
for (int x : a) in.check(x >= 0, "高度应非负");
return s.trap(a);
