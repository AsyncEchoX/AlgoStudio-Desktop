class Solution {
public:
    vector<vector<int>> subsets(vector<int>& a) { // @5
        vector<vector<int>> ans; // @6
        ans.push_back({}); // @7
        for (int i = 0; i < int(a.size()); i++) { // @8
            int size = ans.size(); // @9
            for (int j = 0; j < size; j++) { // @10
                vector<int> row = ans[j]; // @11
                row.push_back(a[i]); // @12
                ans.push_back(row); // @13
            }
        }
        return ans; // @16
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 7 && set<int>(a.begin(), a.end()).size() == a.size(), "请提供至多 7 个互不相同的整数");
return s.subsets(a);
