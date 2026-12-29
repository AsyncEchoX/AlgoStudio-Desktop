class Solution {
public:
    vector<vector<int>> insert(vector<vector<int>>& intervals, vector<int>& extra) { // @5
        vector<vector<int>> result = vector<vector<int>>(); // @6
        int n = int(intervals.size()); // @7
        int left = extra[0]; // @8
        int right = extra[1]; // @9
        int i = 0; // @10
        while (i < n && intervals[i][1] < left) { // @11
            result.push_back(intervals[i]); // @12
            i += 1; // @13
        }
        while (i < n && intervals[i][0] <= right) { // @15
            left = std::min(left, intervals[i][0]); // @16
            right = std::max(right, intervals[i][1]); // @17
            i += 1; // @18
        }
        result.push_back(vector<int>{left, right}); // @20
        while (i < n) { // @21
            result.push_back(intervals[i]); // @22
            i += 1; // @23
        }
        return result; // @25
    }
};
%%
auto intervals = in.grid();
auto extra = in.ints();
in.check(int(intervals.size()) <= 40 && int(extra.size()) == 2 && extra[0] <= extra[1], "最多 40 段。新区间需要两个有序端点。"s);
for (int z = 0; z < int(intervals.size()); ++z) {
    in.check(int(intervals[z].size()) == 2 && intervals[z][0] <= intervals[z][1], "每一行应是一个合法闭区间。"s);
    in.check(z == 0 || intervals[z - 1][1] < intervals[z][0], "原区间必须有序且互不相交。"s);
}
return s.insert(intervals, extra);
