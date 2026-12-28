class Solution {
public:
    vector<int> twoSum(const vector<int>& a, int target) { // @5
        vector<int> idx(a.size()); // @6
        for (int i = 0; i < int(a.size()); i++) idx[i] = i; // @7
        stable_sort(idx.begin(), idx.end(), [&](int i, int j){ return a[i] < a[j]; }); // @8
        int l = 0, r = int(a.size()) - 1, x = -1, y = int(a.size()); // @9
        while (l < r) { // @10
            long long sum = 1LL*a[idx[l]] + a[idx[r]]; // @11
            if (sum < target) { // @12
                l++; // @13
            } else if (sum > target) { // @14
                r--; // @15
            } else { // @16
                int p = r; // @17
                while (p > l + 1 && a[idx[p-1]] == a[idx[r]]) p--; // @18
                int i = min(idx[l], idx[p]), j = max(idx[l], idx[p]); // @19
                if (j < y || (j == y && i < x)) { // @20
                    x = i; // @21
                    y = j; // @22
                }
                r = p - 1; // @24
                l++; // @25
            }
        }
        return x < 0 ? vector<int>{} : vector<int>{x,y}; // @28
    }
};
%%
auto a = in.ints();
return s.twoSum(a, in.num());
