class Solution {
public:
    vector<vector<int>> combine(int n, int k) { // @5
        vector<int> path = vector<int>(); // @6
        for (int i = 0; i < k; ++i) { // @7
            path.push_back(i + 1); // @8
        }
        vector<vector<int>> ans = vector<vector<int>>(); // @10
        while (true) { // @11
            ans.push_back(path); // @12
            int pivot = k - 1; // @13
            while (pivot >= 0 && path[pivot] == n - k + pivot + 1) { // @14
                pivot -= 1; // @15
            }
            if (pivot < 0) { // @17
                break; // @18
            }
            path[pivot] += 1; // @20
            for (int j = pivot + 1; j < k; ++j) { // @21
                path[j] = path[j - 1] + 1; // @22
            }
        }
        return ans; // @25
    }
};
%%
auto n = in.num();
auto k = in.num();
in.check(0 <= k && k <= n && n <= 8, "请满足 0 ≤ k ≤ n ≤ 8。"s);
return s.combine(n, k);
