class Solution {
public:
    vector<vector<int>> threeSum(vector<int>& a) { // @5
        vector<vector<int>> ans; // @6
        sort(a.begin(), a.end()); // @7
        for (int i = 0; i + 2 < int(a.size()); i++) { // @8
            if (i > 0 && a[i] == a[i - 1]) continue; // @9
            unordered_map<int,int> freq; // @10
            for (int k = i + 1; k < int(a.size()); k++) { // @11
                ++freq[a[k]]; // @12
            }
            for (int j = i + 1; j + 1 < int(a.size()); j++) { // @14
                --freq[a[j]]; // @15
                if (j > i + 1 && a[j] == a[j - 1]) continue; // @16
                long long need = -1LL*a[i] - a[j]; // @17
                if (need >= INT_MIN && need <= INT_MAX && freq.count(int(need)) && freq.at(int(need)) > 0) { // @18
                    ans.push_back({a[i], a[j], int(need)}); // @19
                }
            }
        }
        return ans; // @23
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 36, "最多 36 项");
return s.threeSum(a);
