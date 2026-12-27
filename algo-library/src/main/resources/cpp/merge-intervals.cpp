class Solution {
public:
    vector<vector<int>> merge(vector<vector<int>>& intervals) { // @5
        stable_sort(intervals.begin(), intervals.end(), [](const auto& a, const auto& b) { return a[0] < b[0]; }); // @6 按左端点排序，相同起点保持原顺序
        vector<vector<int>> ans; // @7
        for (int i = 0; i < int(intervals.size()); ++i) { // @8
            const auto& cur = intervals[i]; // @9
            if (ans.empty() || cur[0] > ans.back()[1]) { // @10
                ans.push_back(cur); // @11 新建一段，复制原区间
            } else { // @12
                auto& last = ans.back(); // @13 取引用才能修改已保存的右端点
                last[1] = max(last[1], cur[1]); // @14
            }
        }
        return ans; // @17 结果已按起点排序
    }
};
%%
auto a = in.grid();
for (const auto& x : a) in.check(x.size() == 2 && x[0] <= x[1], "每个区间必须给出起点和不小于起点的终点");
return s.merge(a);
