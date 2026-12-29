class Solution {
public:
    int findJudge(int n, vector<vector<int>>& trust) { // @5
        vector<int> active(n + 1); // @6
        for (const auto& e : trust) { // @7
            active[e[0]] = 1; // @8
        }
        int candidate = 0; // @10
        for (int i = 1; i < n + 1; ++i) { // @11
            if (active[i] == 0) { // @12
                if (candidate != 0) { // @13
                    return -1; // @14
                }
                candidate = i; // @16
            }
        }
        if (candidate == 0) { // @19
            return -1; // @20
        }
        int votes = 0; // @22
        for (const auto& e : trust) { // @23
            if (e[1] == candidate) { // @24
                votes += 1; // @25
            }
        }
        return votes == n - 1 ? candidate : -1; // @28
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
