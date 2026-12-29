class Solution {
public:
    int leastBricks(vector<vector<int>>& wall) { // @5
        unordered_map<int, int> freq = unordered_map<int, int>(); // @6
        int best = 0; // @7
        for (const auto& row : wall) { // @8
            int pos = 0; // @9
            for (int i = 0; i < int(row.size()) - 1; ++i) { // @10
                pos += row[i]; // @11
                freq[pos] = (freq.contains(pos) ? freq.at(pos) : 0) + 1; // @12
                best = std::max(best, freq[pos]); // @13
            }
        }
        return int(wall.size()) - best; // @16
    }
};
%%
string rowText=in.line();
vector<vector<int>> wall;
for (size_t start=0; start<rowText.size();) {
    size_t pos=rowText.find("；",start);
    if (pos==string::npos) break;
    rowText.replace(pos,3,";");
    start=pos+1;
}
if (rowText!="[]") {
    size_t beginIn=0;
    for (size_t endIn=0;endIn<=rowText.size();endIn++) {
        if (endIn==rowText.size() || rowText[endIn]==';') {
            auto row=in.numbers(rowText.substr(beginIn,endIn-beginIn));
            in.check(!row.empty() && row.size()<=64 && wall.size()<64,"每行应有 1 至 64 个整数，最多 64 行。");
            wall.push_back(row);
            beginIn=endIn+1;
        }
    }
}
in.check(1 <= int(wall.size()) && int(wall.size()) <= 12, "墙高应在 1 至 12 之间。"s);
int width = 0;
for (const auto& rowIn : wall) {
    in.check(1 <= int(rowIn.size()) && int(rowIn.size()) <= 12, "每行 1 至 12 块砖。"s);
    int totalIn = 0;
    for (int brickIn : rowIn) {
        in.check(1 <= brickIn && brickIn <= 1000000, "每块砖宽度为 1 到一百万。"s);
        totalIn += brickIn;
    }
    in.check(width == 0 || width == totalIn, "每一行必须等宽。"s);
    width = totalIn;
}
return s.leastBricks(wall);
