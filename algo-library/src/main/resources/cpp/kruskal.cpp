class Solution {
public:
    optional<long long> mst(int n, vector<vector<int>>& edges) { // @5 不连通时用空的 optional 表示无解
        stable_sort(edges.begin(), edges.end(), [](const auto& a, const auto& b) { return a[2] < b[2]; }); // @6 权值递增，相等时保持输入顺序
        vector<int> parent(n), size(n); // @7
        for (int i = 0; i < n; ++i) { // @8
            parent[i] = i; // @9
            size[i] = 1; // @10
        }
        long long cost = 0; // @12
        int chosen = 0; // @13
        for (const auto& e : edges) { // @14
            if (chosen == n - 1) break; // @15
            int a = find(parent, e[0]); // @16
            int b = find(parent, e[1]); // @17
            if (a == b) continue; // @18
            if (size[a] < size[b]) { // @19
                swap(a, b); // @20 按分量大小交换根的角色
            }
            parent[b] = a; // @22
            size[a] += size[b]; // @23
            cost += e[2]; // @24
            ++chosen; // @25
        }
        return chosen == n - 1 ? optional<long long>(cost) : nullopt; // @27 边数不足时没有生成树
    }
private:
    int find(vector<int>& parent, int x) { // @30
        while (x != parent[x]) { // @31
            parent[x] = parent[parent[x]]; // @32
            x = parent[x]; // @33
        }
        return x; // @35
    }
};
%%
int n = in.range(in.num(), 1, 16);
auto edges = in.grid();
in.check(edges.size() <= 48, "最多 48 条边");
for (const auto& e : edges) {
    in.check(e.size() == 3, "每条边需要 3 个数");
    in.range(e[0], 0, n-1);
    in.range(e[1], 0, n-1);
}
auto cost = s.mst(n, edges);
return cost ? to_string(*cost) : string("图不连通");
