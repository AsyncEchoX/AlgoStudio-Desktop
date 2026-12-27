class Solution {
public:
    vector<vector<int>> threeSum(vector<int>& a) { // @5
        vector<vector<int>> ans; // @6
        sort(a.begin(), a.end()); // @7
        for (int i = 0; i + 2 < int(a.size()); ++i) { // @8
            if (i > 0 && a[i] == a[i - 1]) { // @9
                continue; // @10
            }
            int l = i + 1, r = int(a.size()) - 1; // @12
            while (l < r) { // @13
                long long sum = 1LL * a[i] + a[l] + a[r]; // @14
                if (sum < 0) { // @15
                    ++l; // @16
                } else if (sum > 0) { // @17
                    --r; // @18
                } else { // @19
                    ans.push_back({a[i], a[l], a[r]}); // @20
                    int x = a[l], y = a[r]; // @21
                    while (l < r && a[l] == x) ++l; // @22
                    while (l < r && a[r] == y) --r; // @23
                }
            }
        }
        return ans; // @27
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 36, "最多 36 项");
return s.threeSum(a);
