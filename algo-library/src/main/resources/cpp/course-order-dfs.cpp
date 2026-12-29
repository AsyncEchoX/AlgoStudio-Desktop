class Solution {
public:
    vector<int> findOrder(int n, vector<vector<int>>& pairs) { // @5
        vector<vector<int>> deps = vector<vector<int>>(); // @6
        for (int i = 0; i < n; ++i) { // @7
            deps.push_back(vector<int>()); // @8
        }
        for (const auto& pair : pairs) { // @10
            deps[pair[0]].push_back(pair[1]); // @11
        }
        vector<int> color = vector<int>(n); // @13
        vector<int> ans = vector<int>(); // @14
        for (int start = 0; start < n; ++start) { // @15
            bool ok = visit(start, deps, color, ans); // @16
            if (!ok) { // @17
                ans.clear(); // @18
                return ans; // @19
            }
        }
        return ans; // @22
    }

    bool visit(int course, vector<vector<int>>& deps, vector<int>& color, vector<int>& ans) { // @25
        if (color[course] == 1) { // @26
            return false; // @27
        }
        if (color[course] == 2) { // @29
            return true; // @30
        }
        color[course] = 1; // @32
        for (int pre : deps[course]) { // @33
            bool ok = visit(pre, deps, color, ans); // @34
            if (!ok) { // @35
                return false; // @36
            }
        }
        color[course] = 2; // @39
        ans.push_back(course); // @40
        return true; // @41
    }
};
%%
auto n = in.num();
auto pairs = in.grid();
in.check(1 <= n && n <= 16, "n 取值为 1 至 16。"s);
in.check(int(pairs.size()) <= 48, "依赖关系不能超过 48 对。"s);
for (const auto& pair : pairs) {
    in.check(int(pair.size()) == 2 && (0 <= pair[0] && pair[0] < n) && (0 <= pair[1] && pair[1] < n), "依赖应为合法的课程编号对。"s);
}
return s.findOrder(n, pairs);
