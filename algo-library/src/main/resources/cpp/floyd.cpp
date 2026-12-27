class Solution {
public:
    optional<vector<vector<long long>>> allPairs(int n, const vector<vector<int>>& edges) { // @5 无负环时返回完整距离表
        constexpr long long INF = LLONG_MAX; // @6
        vector<vector<long long>> d(n, vector<long long>(n)); // @7
        for (int i = 0; i < n; ++i) { // @8
            fill(d[i].begin(), d[i].end(), INF); // @9 当前行初始不可达
            d[i][i] = 0; // @10
        }
        for (const auto& e : edges) { // @12
            d[e[0]][e[1]] = min(d[e[0]][e[1]], 1LL * e[2]); // @13 统一为 64 位后保留最短的直达边
        }
        for (int k = 0; k < n; ++k) { // @15
            for (int i = 0; i < n; ++i) { // @16
                for (int j = 0; j < n; ++j) { // @17
                    if (d[i][k] == INF || d[k][j] == INF) continue; // @18
                    long long via = d[i][k] + d[k][j]; // @19
                    d[i][j] = min(d[i][j], via); // @20
                }
            }
        }
        for (int i = 0; i < n; ++i) { // @24
            if (d[i][i] < 0) { // @25
                return nullopt; // @26 自己回到自己的距离为负，存在负环
            }
        }
        return d; // @29
    }
};
%%
int n = in.range(in.num(), 1, 8);
auto edges = in.grid();
in.check(edges.size() <= 32, "最多 32 条边");
for (const auto& e : edges) {
    in.check(e.size() == 3, "每条边需要 3 个数");
    in.range(e[0], 0, n-1);
    in.range(e[1], 0, n-1);
}
auto d = s.allPairs(n, edges);
if (!d) return string("存在负环");
vector<vector<string>> display(n, vector<string>(n));
for (int i = 0; i < n; ++i) for (int j = 0; j < n; ++j)
    display[i][j] = (*d)[i][j] == LLONG_MAX ? "∞" : to_string((*d)[i][j]);
return render(display);
