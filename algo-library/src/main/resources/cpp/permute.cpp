class Solution {
public:
    vector<vector<int>> permute(vector<int>& nums) { // @5
        vector<vector<int>> ans; // @6
        dfs(nums, 0, ans); // @7
        return ans; // @8
    }
private:
    void dfs(vector<int>& a, int pos, vector<vector<int>>& ans) { // @11
        if (pos == int(a.size())) { // @12
            ans.push_back(a); // @13 直接复制当前排列，后续交换不影响它
            return; // @14
        }
        for (int j = pos; j < int(a.size()); ++j) { // @16
            swap(a, pos, j); // @17
            dfs(a, pos + 1, ans); // @18
            swap(a, pos, j); // @19
        }
        return; // @21
    }

    void swap(vector<int>& a, int i, int j) { // @24 交换两个下标处的值
        int tmp = a[i]; // @25
        a[i] = a[j]; // @26
        a[j] = tmp; // @27
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 5 && set<int>(a.begin(), a.end()).size() == a.size(), "请提供至多 5 个互不相同的整数");
return s.permute(a);
