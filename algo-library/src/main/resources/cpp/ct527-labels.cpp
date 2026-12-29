class Solution {
public:
    bool possibleBipartition(int n, vector<vector<int>>& dislikes) { // @5
        vector<int> tag(n + 1); // @6
        for (int i = 1; i < n + 1; ++i) { // @7
            tag[i] = i; // @8
        }
        for (const auto& e : dislikes) { // @10
            int a = tag[e[0]]; // @11
            int b = tag[e[1]]; // @12
            if (a == b) { // @13
                return false; // @14
            }
            if (a != -b) { // @16
                for (int i = 1; i < n + 1; ++i) { // @17
                    if (tag[i] == b) { // @18
                        tag[i] = -a; // @19
                    }
                    if (tag[i] == -b) { // @21
                        tag[i] = a; // @22
                    }
                }
            }
        }
        return true; // @27
    }
};
%%
int n = in.range(in.num(), 1, 16);
auto a = in.grid();
in.check(a.size() <= 40, "至多 40 对。");
set<int> pairs;
for (const auto& e : a) {
    in.check(e.size() == 2 && 1 <= e[0] && e[0] < e[1] && e[1] <= n, "需要两个递增的有效编号。");
    in.check(pairs.insert(e[0] * n + e[1]).second, "关系不能重复。");
}
return s.possibleBipartition(n, a);
