class Solution {
public:
    vector<vector<int>> threeSum(vector<int>& a) { // @5
        vector<vector<int>> ans; // @6
        sort(a.begin(), a.end()); // @7
        for (int i = 0; i + 2 < int(a.size()); i++) { // @8
            if (i > 0 && a[i] == a[i - 1]) continue; // @9
            for (int j = i + 1; j + 1 < int(a.size()); j++) { // @10
                if (j > i + 1 && a[j] == a[j - 1]) continue; // @11
                for (int k = j + 1; k < int(a.size()); k++) { // @12
                    if (k > j + 1 && a[k] == a[k - 1]) continue; // @13
                    long long sum = 1LL*a[i] + a[j] + a[k]; // @14
                    if (sum == 0) { // @15
                        ans.push_back({a[i], a[j], a[k]}); // @16
                    }
                }
            }
        }
        return ans; // @21
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 36, "最多 36 项");
return s.threeSum(a);
