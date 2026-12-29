class Solution {
public:
    int jobScheduling(vector<int>& starts, vector<int>& ends, vector<int>& profits) { // @5
        int n = int(starts.size()); // @6
        vector<vector<int>> jobs = vector<vector<int>>(n, vector<int>(3)); // @7
        for (int i = 0; i < n; ++i) { // @8
            jobs[i][0] = starts[i]; // @9
            jobs[i][1] = ends[i]; // @10
            jobs[i][2] = profits[i]; // @11
        }
        stable_sort(jobs.begin(), jobs.end(), [](const auto& x, const auto& y) { return x[0] < y[0]; }); // @13
        priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>> heap = priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>>(); // @14
        int ready = 0; // @15
        int best = 0; // @16
        for (const auto& job : jobs) { // @17
            while (int(heap.size()) > 0 && heap.top()[0] <= job[0]) { // @18
                ready = std::max(ready, heap.top()[1]); // @19
                heap.pop(); // @20
            }
            int gain = ready + job[2]; // @22
            heap.push(vector<int>{job[1], gain}); // @23
            best = std::max(best, gain); // @24
        }
        return best; // @26
    }
};
%%
auto starts = in.ints();
auto ends = in.ints();
auto profits = in.ints();
in.check(0 <= int(starts.size()) && int(starts.size()) <= 30, "starts 长度应在 0 到 30 之间。"s);
for (int item : starts) {
    in.check(0 <= item && item <= 1000000, "starts 每个值应在 0 至 1000000 之间。"s);
}
in.check(0 <= int(ends.size()) && int(ends.size()) <= 30, "ends 长度应在 0 到 30 之间。"s);
for (int item : ends) {
    in.check(0 <= item && item <= 1000000, "ends 每个值应在 0 至 1000000 之间。"s);
}
in.check(0 <= int(profits.size()) && int(profits.size()) <= 30, "profits 长度应在 0 到 30 之间。"s);
for (int item : profits) {
    in.check(0 <= item && item <= 1000000, "profits 每个值应在 0 至 1000000 之间。"s);
}
in.check(int(starts.size()) == int(ends.size()) && int(ends.size()) == int(profits.size()), "三行需要等长。"s);
for (int iIn = 0; iIn < int(starts.size()); ++iIn) {
    in.check(starts[iIn] < ends[iIn], "每份工作的结束时刻必须晚于开始时刻。"s);
}
return s.jobScheduling(starts, ends, profits);
