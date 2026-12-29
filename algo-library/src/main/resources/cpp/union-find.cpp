class Solution {
public:
    int countComponents(int n, const vector<vector<int>>& edges) { // @5
        vector<int> parent(n), size(n); // @6
        for (int i = 0; i < n; ++i) { // @7
            parent[i] = i; // @8
            size[i] = 1; // @9
        }
        int groups = n; // @11
        for (const auto& e : edges) { // @12
            int a = find(parent, e[0]); // @13
            int b = find(parent, e[1]); // @14
            if (a == b) continue; // @15
            if (size[a] < size[b]) { // @16
                swap(a, b); // @17 保证大树的根是 a
            }
            parent[b] = a; // @19
            size[a] += size[b]; // @20
            --groups; // @21
        }
        return groups; // @23
    }
private:
    int find(const vector<int>& parent, int x) { // @26
        while (parent[x] != x) { // @27
            x = parent[x]; // @28
        }
        return x; // @30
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
return s.countComponents(n, edges);
