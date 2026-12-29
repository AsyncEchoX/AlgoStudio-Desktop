class Solution {
public:
    int findJudge(int n, vector<vector<int>>& trust) { // @5
        vector<int> score(n + 1); // @6
        for (const auto& e : trust) { // @7
            score[e[0]] -= 1; // @8
            score[e[1]] += 1; // @9
        }
        for (int i = 1; i < n + 1; ++i) { // @11
            if (score[i] == n - 1) { // @12
                return i; // @13
            }
        }
        return -1; // @16
    }
};
%%
int n = in.range(in.num(), 1, 24);
auto a = in.grid();
in.check(a.size() <= 64, "至多 64 条关系。");
set<int> seen;
for (auto& e : a) {
    in.check(e.size() == 2 && e[0] != e[1], "请输入两位不同居民。");
    in.range(e[0], 1, n);
    in.range(e[1], 1, n);
    in.check(seen.insert(e[0]*n + e[1]).second, "信任关系不得重复。");
}
return s.findJudge(n, a);
