class Solution {
public:
    vector<vector<int>> permute(const vector<int>& a) { // @5
        vector<vector<int>> ans; // @6
        vector<bool> used(int(a.size())); // @7
        vector<int> path; // @8
        dfs(a, used, path, ans); // @9
        return ans; // @10
    }
    void dfs(const vector<int>& a, vector<bool>& used, vector<int>& path, vector<vector<int>>& ans) { // @12
        if (path.size() == a.size()) { // @13
            ans.push_back(path); // @14
            return; // @15
        }
        for (int i = 0; i < int(a.size()); i++) { // @17
            if (used[i]) continue; // @18
            used[i] = true; // @19
            path.push_back(a[i]); // @20
            dfs(a, used, path, ans); // @21
            path.pop_back(); // @22
            used[i] = false; // @23
        }
        return; // @25
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 5 && set<int>(a.begin(), a.end()).size() == a.size(), "请提供至多 5 个互不相同的整数");
return s.permute(a);
