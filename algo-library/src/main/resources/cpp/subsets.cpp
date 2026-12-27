class Solution {
public:
    vector<vector<int>> subsets(const vector<int>& nums) { // @5
        vector<vector<int>> ans; // @6
        vector<int> path; // 递归根对应空子集
        dfs(nums, 0, path, ans); // @7
        return ans; // @8
    }
private:
    void dfs(const vector<int>& nums, int start, vector<int>& path, vector<vector<int>>& ans) { // @11 path 和 ans 都由调用者持有
        ans.push_back(path); // @12 每个前缀都是一个子集，立即按值拷贝
        for (int i = start; i < int(nums.size()); ++i) { // @13
            path.push_back(nums[i]); // @14
            dfs(nums, i + 1, path, ans); // @15
            path.pop_back(); // @16 撤销最后一次选择
        }
        return; // @18
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 7 && set<int>(a.begin(), a.end()).size() == a.size(), "请提供至多 7 个互不相同的整数");
return s.subsets(a);
