class Solution {
public:
    int firstMissingPositive(vector<int>& a) { // @5
        int n = int(a.size()); // @6
        for (int i = 0; i < n; i++) { // @7
            if (a[i] <= 0 || a[i] > n) { // @8
                a[i] = n + 1; // @9
            }
        }
        for (int i = 0; i < n; i++) { // @12
            int x = abs(a[i]); // @13
            if (x <= n) { // @14
                a[x - 1] = -abs(a[x - 1]); // @15
            }
        }
        for (int i = 0; i < n; i++) { // @18
            if (a[i] > 0) { // @19
                return i + 1; // @20
            }
        }
        return n + 1; // @23
    }
};
%%
auto a = in.ints();
return s.firstMissingPositive(a);
