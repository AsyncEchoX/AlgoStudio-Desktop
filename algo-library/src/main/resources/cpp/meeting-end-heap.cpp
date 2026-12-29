class Solution {
public:
    int minMeetingRooms(vector<vector<int>>& intervals) { // @5
        stable_sort(intervals.begin(), intervals.end(), [](const auto& x, const auto& y) { return x[0] < y[0]; }); // @6
        priority_queue<int, vector<int>, greater<int>> heap = priority_queue<int, vector<int>, greater<int>>(); // @7
        for (const auto& meeting : intervals) { // @8
            if (int(heap.size()) > 0 && heap.top() <= meeting[0]) { // @9
                heap.pop(); // @10
            }
            heap.push(meeting[1]); // @12
        }
        return int(heap.size()); // @14
    }
};
%%
auto intervals = in.grid();
in.check(int(intervals.size()) <= 48, "最多 48 场会议。"s);
for (const auto& slot : intervals) {
    in.check(int(slot.size()) == 2 && (0 <= slot[0] && slot[0] < slot[1]), "每场会议应有一对非负时间且开始早于结束。"s);
}
return s.minMeetingRooms(intervals);
