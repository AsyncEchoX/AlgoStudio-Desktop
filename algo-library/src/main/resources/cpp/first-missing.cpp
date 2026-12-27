class Solution {
public:
    int firstMissingPositive(vector<int>& a) { // @5
        int n = int(a.size()); // @6
        for (int i = 0; i < n; ++i) { // @7
            while (a[i] >= 1 && a[i] <= n && a[a[i] - 1] != a[i]) { // @8
                int x = a[i], dest = x - 1; // @9
                a[i] = a[dest]; // @10
                a[dest] = x; // @11
            }
        }
        for (int i = 0; i < n; ++i) { // @14
            if (a[i] != i + 1) { // @15
                return i + 1; // @16
            }
        }
        return n + 1; // @19
    }
};
%%
auto a = in.ints();
return s.firstMissingPositive(a);
