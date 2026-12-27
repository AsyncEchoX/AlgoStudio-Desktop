class Solution {
public:
    vector<vector<int>> combine(int n, int k) { // @5 枚举从 1 到 n 中选出的 k 个递增数字
        vector<vector<int>> ans; // @6 每个内层 vector 都保存一个独立答案
        vector<int> path; // @7 所有递归层共享这条路径
        dfs(1, n, k, path, ans); // @8
        return ans; // @9
    }
private:
    void dfs(int start, int n, int k, vector<int>& path, vector<vector<int>>& ans) { // @12,13 引用传参，当前层直接维护共享路径和答案
        int need = k - int(path.size()); // @14 还需要填入的数字个数
        if (need == 0) { // @15
            ans.push_back(path); // @16 push_back 拷贝当前路径，之后撤销不会改变旧答案
            return; // @17
        }
        for (int x = start; x <= n; ++x) { // @19
            if (n - x + 1 < need) { // @20
                break; // @21
            }
            path.push_back(x); // @23 选择本层候选，追加到路径末尾
            dfs(x + 1, n, k, path, ans); // @24
            path.pop_back(); // @25 撤销刚才的选择，恢复父层路径
        }
        return; // @27
    }
};
%%
int n = in.range(in.num(), 0, 8);
int k = in.range(in.num(), 0, n);
return s.combine(n, k);
