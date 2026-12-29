class Solution {
public:
    vector<vector<int>> insert(vector<vector<int>>& intervals, vector<int>& extra) { // @5
        int left = 0; // @6
        int high = int(intervals.size()); // @7
        while (left < high) { // @8
            int mid = (left + high) / 2; // @9
            if (intervals[mid][1] < extra[0]) { // @10
                left = mid + 1; // @11
            } else { // @12
                high = mid; // @13
            }
        }
        int right = left; // @16
        high = int(intervals.size()); // @17
        while (right < high) { // @18
            int mid = (right + high) / 2; // @19
            if (intervals[mid][0] <= extra[1]) { // @20
                right = mid + 1; // @21
            } else { // @22
                high = mid; // @23
            }
        }
        vector<vector<int>> result = vector<vector<int>>(); // @26
        for (int i = 0; i < left; ++i) { // @27
            result.push_back(intervals[i]); // @28
        }
        int start = extra[0]; // @30
        int end = extra[1]; // @31
        if (left < right) { // @32
            start = std::min(start, intervals[left][0]); // @33
            end = std::max(end, intervals[right - 1][1]); // @34
        }
        result.push_back(vector<int>{start, end}); // @36
        for (int i = right; i < int(intervals.size()); ++i) { // @37
            result.push_back(intervals[i]); // @38
        }
        return result; // @40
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
