class Solution {
public:
    vector<vector<int>> permuteUnique(vector<int>& nums) { // @5
        sort(nums.begin(), nums.end()); // @6 排序后相同副本相邻
        vector<vector<int>> ans; // @7
        vector<char> used(nums.size(), false); // @8 每个下标分别记录是否在路径中
        vector<int> path; // 保存当前排列的前缀
        dfs(nums, used, path, ans); // @9
        return ans; // @10
    }
private:
    void dfs(const vector<int>& a, vector<char>& used, vector<int>& path, vector<vector<int>>& ans) { // @13
        if (path.size() == a.size()) { // @14
            ans.push_back(path); // @15 复制这一种互异排列
            return; // @16
        }
        for (int i = 0; i < int(a.size()); ++i) { // @18
            if (used[i]) continue; // @19
            if (i > 0 && a[i] == a[i - 1] && !used[i - 1]) { // @20
                continue; // @21
            }
            used[i] = true; // @23
            path.push_back(a[i]); // @24
            dfs(a, used, path, ans); // @25
            path.pop_back(); // @26
            used[i] = false; // @27
        }
        return; // @29
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 5, "全排列演示最多 5 项");
return s.permuteUnique(a);
