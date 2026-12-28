class Solution {
public:
    vector<vector<int>> permute(vector<int>& a) { // @5
        vector<vector<int>> ans; // @6
        sort(a.begin(),a.end()); // @7
        while (true) { // @8
            ans.push_back(a); // @9
            int i = int(a.size()) - 2; // @10
            while (i >= 0 && a[i] > a[i+1]) i--; // @11
            if (i < 0) break; // @12
            int j = int(a.size()) - 1; // @13
            while (a[j] < a[i]) j--; // @14
            int v = a[i]; // @15
            a[i] = a[j]; // @16
            a[j] = v; // @17
            for (int l = i + 1, r = int(a.size()) - 1; l < r; l++, r--) { // @18
                v = a[l]; // @19
                a[l] = a[r]; // @20
                a[r] = v; // @21
            }
        }
        return ans; // @24
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 5 && set<int>(a.begin(), a.end()).size() == a.size(), "请提供至多 5 个互不相同的整数");
return s.permute(a);
