class Solution {
public:
    vector<vector<int>> combinationSum(vector<int>& candidates, int target) { // @5
        sort(candidates.begin(), candidates.end()); // @6
        vector<vector<int>> ans; // @7
        vector<int> path; // 根结点还没有使用任何候选
        dfs(candidates, 0, target, path, ans); // @8
        return ans; // @9
    }
private:
    void dfs(const vector<int>& a, int start, int remain, vector<int>& path, vector<vector<int>>& ans) { // @12
        if (remain == 0) { // @13
            ans.push_back(path); // @14 每个满足总和的答案都要复制
            return; // @15
        }
        for (int i = start; i < int(a.size()); ++i) { // @17
            if (a[i] > remain) { // @18
                break; // @19
            }
            path.push_back(a[i]); // @21
            dfs(a, i, remain - a[i], path, ans); // @22
            path.pop_back(); // @23 撤销当前候选
        }
        return; // @25
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 6 && set<int>(a.begin(), a.end()).size() == a.size(), "请提供至多 6 个互不相同的整数");
for (int x : a) in.check(x > 0, "候选值必须为正");
return s.combinationSum(a, in.range(in.num(), 0, 12));
