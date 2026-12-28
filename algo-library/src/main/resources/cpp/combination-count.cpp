class Solution {
public:
    vector<vector<int>> combinationSum(vector<int>& a, int target) { // @5
        vector<vector<int>> ans; // @6
        vector<int> path; // @7
        sort(a.begin(), a.end()); // @8
        choose(a, 0, target, path, ans); // @9
        return ans; // @10
    }
    void choose(vector<int>& a, int i, int rest, vector<int>& path, vector<vector<int>>& ans) { // @12
        if (rest == 0) { // @13
            ans.push_back(path); // @14
            return; // @15
        }
        if (i == int(a.size()) || a[i] > rest) { // @17
            return; // @18
        }
        int size = int(path.size()); // @20
        int max = rest / a[i]; // @21
        for (int k = max; k >= 0; k--) { // @22
            for (int j = 0; j < k; j++) { // @23
                path.push_back(a[i]); // @24
            }
            choose(a, i + 1, rest - k * a[i], path, ans); // @26
            while (int(path.size()) > size) { // @27
                path.pop_back(); // @28
            }
        }
        return; // @31
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 6 && set<int>(a.begin(), a.end()).size() == a.size(), "请提供至多 6 个互不相同的整数");
for (int x : a) in.check(x > 0, "候选值必须为正");
return s.combinationSum(a, in.range(in.num(), 0, 12));
