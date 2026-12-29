class Solution {
public:
    int findMinDifference(vector<string>& times) { // @5
        vector<int> minutes = vector<int>(int(times.size())); // @6
        for (int i = 0; i < int(times.size()); ++i) { // @7
            minutes[i] = stoi(times[i].substr(0, 2 - 0)) * 60 + stoi(times[i].substr(3, (int(times[i].size())) - 3)); // @8
        }
        sort(minutes.begin(), minutes.end()); // @10
        int best = minutes[0] + 1440 - minutes[int(minutes.size()) - 1]; // @11
        for (int i = 1; i < int(minutes.size()); ++i) { // @12
            best = std::min(best, minutes[i] - minutes[i - 1]); // @13
        }
        return best; // @15
    }
};
%%
auto times = in.words();
in.check(2 <= int(times.size()) && int(times.size()) <= 48, "请输入 2 至 48 条记录。"s);
for (const auto& timestamp : times) {
    in.check(int(timestamp.size()) == 5 && timestamp[2] == ':', "时刻格式应为 HH:mm。"s);
    in.check((timestamp[0] >= '0' && timestamp[0] <= '9') && (timestamp[1] >= '0' && timestamp[1] <= '9') && (timestamp[3] >= '0' && timestamp[3] <= '9') && (timestamp[4] >= '0' && timestamp[4] <= '9'), "请用数字表示时和分。"s);
    in.check(stoi(timestamp.substr(0, 2 - 0)) <= 23 && stoi(timestamp.substr(3, (int(timestamp.size())) - 3)) <= 59, "请检查时和分的范围。"s);
}
return s.findMinDifference(times);
