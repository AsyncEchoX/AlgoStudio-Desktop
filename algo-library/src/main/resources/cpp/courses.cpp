class Solution {
public:
    bool canFinish(int numCourses, const vector<vector<int>>& prerequisites) { // @5
        vector<vector<int>> g(numCourses); // @6,7 第 i 行保存学完课程 i 后可以继续的课
        for (const auto& p : prerequisites) g[p[1]].push_back(p[0]); // @8
        vector<int> color(numCourses, 0); // @9
        for (int i = 0; i < numCourses; ++i) { // @10
            if (color[i] == 0 && hasCycle(i, g, color)) { // @11
                return false; // @12
            }
        }
        return true; // @15
    }
private:
    bool hasCycle(int u, const vector<vector<int>>& g, vector<int>& color) { // @18
        color[u] = 1; // @19
        for (int v : g[u]) { // @20
            if (color[v] == 1) { // @21
                return true; // @22
            }
            if (color[v] == 0 && hasCycle(v, g, color)) { // @24
                return true; // @25
            }
        }
        color[u] = 2; // @28
        return false; // @29
    }
};
%%
int n = in.range(in.num(), 1, 16);
auto edges = in.grid();
in.check(edges.size() <= 48, "最多 48 条边");
for (const auto& e : edges) {
    in.check(e.size() == 2, "每条边需要 2 个数");
    in.range(e[0], 0, n-1);
    in.range(e[1], 0, n-1);
}
return s.canFinish(n, edges);
