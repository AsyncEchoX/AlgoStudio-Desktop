class Solution {
public:
    vector<vector<int>> subsets(vector<int>& a) { // @5
        vector<vector<int>> ans; // @6
        int limit = 1 << int(a.size()); // @7
        for (int mask = 0; mask < limit; mask++) { // @8
            vector<int> row; // @9
            for (int i = 0; i < int(a.size()); i++) { // @10
                if ((mask & (1 << i)) != 0) { // @11
                    row.push_back(a[i]); // @12
                }
            }
            ans.push_back(row); // @15
        }
        return ans; // @17
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 7 && set<int>(a.begin(), a.end()).size() == a.size(), "请提供至多 7 个互不相同的整数");
return s.subsets(a);
