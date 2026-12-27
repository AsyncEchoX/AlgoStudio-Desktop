class Solution {
public:
    vector<vector<int>> compress(vector<int>& parent, const vector<int>& queries) { // @5 就地修改父节点数组，依次记录查询结果
        vector<int> roots; // @6
        for (int x : queries) { // @7
            roots.push_back(find(parent, x)); // @8
        }
        return {roots, parent}; // @10 返回根下标序列和最终的父节点数组
    }

    int find(vector<int>& parent, int x) { // @13 查找根并在递归返回时压缩路径
        if (parent[x] == x) { // @14
            return x; // @15
        }
        int root = find(parent, parent[x]); // @17
        parent[x] = root; // @18
        return root; // @19
    }
};
%%
auto parent = in.ints();
auto q = in.ints();
in.check(parent.size() <= 32 && q.size() <= 40, "最多 32 个节点和 40 次查找");
int n = int(parent.size());
for (int p : parent) in.range(p, 0, n - 1);
for (int x : q) in.range(x, 0, n - 1);
for (int i = 0; i < n; ++i) {
    int p = i;
    for (int k = 0; k < n && parent[p] != p; ++k) p = parent[p];
    in.check(parent[p] == p, "父下标中存在非自指环，请提供森林");
}
return s.compress(parent, q);
