class Solution {
public:
    int findMinDifference(vector<string>& times) { // @5
        vector<int> buckets = vector<int>(48); // @6
        for (const auto& clock : times) { // @7
            int minute = stoi(clock.substr(0, 2 - 0)) * 60 + stoi(clock.substr(3, (int(clock.size())) - 3)); // @8
            int slot = minute / 30; // @9
            int bit = 1 << minute % 30; // @10
            if ((buckets[slot] & bit) != 0) { // @11
                return 0; // @12
            }
            buckets[slot] |= bit; // @14
        }
        int first = 1440; // @16
        int prev = -1; // @17
        int best = 1440; // @18
        for (int block = 0; block < 48; ++block) { // @19
            if (buckets[block] == 0) { // @20
                continue; // @21
            }
            for (int pos = 0; pos < 30; ++pos) { // @23
                if ((buckets[block] & 1 << pos) == 0) { // @24
                    continue; // @25
                }
                int now = block * 30 + pos; // @27
                if (prev >= 0) { // @28
                    best = std::min(best, now - prev); // @29
                }
                first = std::min(first, now); // @31
                prev = now; // @32
            }
        }
        return std::min(best, first + 1440 - prev); // @35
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
