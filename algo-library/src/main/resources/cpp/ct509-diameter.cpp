class Solution {
public:
    vector<int> findMinHeightTrees(int n, const vector<vector<int>>& edges) { // @5
        vector<vector<int>> adj; // @6
        for (int i = 0; i < n; i++) { // @7
            adj.emplace_back(); // @8
        }
        for (const auto& e : edges) { // @10
            adj[e[0]].push_back(e[1]); // @11
            adj[e[1]].push_back(e[0]); // @12
        }
        vector<int> parent(n); // @14
        int start = 0, last = 0; // @15
        for (int pass = 0; pass < 2; pass++) { // @16
            fill(parent.begin(), parent.end(), -2); // @17
            parent[start] = -1; // @18
            deque<int> q; // @19
            q.push_back(start); // @20
            while (!q.empty()) { // @21
                last = q.front(); // @22
                q.pop_front(); // 删除刚取出的队首。
                for (int v : adj[last]) { // @23
                    if (parent[v] == -2) { // @24
                        parent[v] = last; // @25
                        q.push_back(v); // @26
                    }
                }
            }
            start = last; // @30
        }
        vector<int> path; // @32
        while (last != -1) { // @33
            path.push_back(last); // @34
            last = parent[last]; // @35
        }
        int mid = int(path.size()) / 2; // @37
        vector<int> result; // @38
        result.push_back(path[mid]); // @39
        if (path.size() % 2 == 0) { // @40
            result.push_back(path[mid - 1]); // @41
        }
        sort(result.begin(), result.end()); // @43
        return result; // @44
    }
};
%%
int n = in.range(in.num(), 1, 24);
auto edges = in.grid();
in.check(int(edges.size()) == n - 1, "树应有 n-1 条边。");
vector<int> group(n);
iota(group.begin(), group.end(), 0);
for (const auto& e : edges) {
    in.check(e.size() == 2, "每条边要有两个端点。");
    int a = group[in.range(e[0], 0, n-1)], b = group[in.range(e[1], 0, n-1)];
    in.check(a != b, "树中不能有环或重边。");
    for (int& x : group) if (x == b) x = a;
}
return s.findMinHeightTrees(n, edges);
