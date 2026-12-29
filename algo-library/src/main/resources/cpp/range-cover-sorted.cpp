class Solution {
public:
    vector<int> smallestRange(vector<vector<int>>& nums) { // @5
        int total = 0; // @6
        for (const auto& row : nums) { // @7
            total += int(row.size()); // @8
        }
        vector<vector<int>> items = vector<vector<int>>(total, vector<int>(2)); // @10
        int pos = 0; // @11
        for (int i = 0; i < int(nums.size()); ++i) { // @12
            for (int value : nums[i]) { // @13
                items[pos][0] = value; // @14
                items[pos][1] = i; // @15
                pos += 1; // @16
            }
        }
        stable_sort(items.begin(), items.end(), [](const auto& x, const auto& y) { return x[0] < y[0]; }); // @19
        vector<int> freq = vector<int>(int(nums.size())); // @20
        int covered = 0; // @21
        int left = 0; // @22
        int bestLeft = items[0][0]; // @23
        int bestRight = items[total - 1][0]; // @24
        for (int right = 0; right < total; ++right) { // @25
            int group = items[right][1]; // @26
            if (freq[group] == 0) { // @27
                covered += 1; // @28
            }
            freq[group] += 1; // @30
            while (covered == int(nums.size())) { // @31
                int low = items[left][0]; // @32
                int high = items[right][0]; // @33
                if (high - low < bestRight - bestLeft) { // @34
                    bestLeft = low; // @35
                    bestRight = high; // @36
                }
                int drop = items[left][1]; // @38
                freq[drop] -= 1; // @39
                if (freq[drop] == 0) { // @40
                    covered -= 1; // @41
                }
                left += 1; // @43
            }
        }
        return vector<int>{bestLeft, bestRight}; // @46
    }
};
%%
string rowText=in.line();
vector<vector<int>> nums;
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
            in.check(!row.empty() && row.size()<=64 && nums.size()<64,"每行应有 1 至 64 个整数，最多 64 行。");
            nums.push_back(row);
            beginIn=endIn+1;
        }
    }
}
in.check(1 <= int(nums.size()) && int(nums.size()) <= 8, "请给出 1 至 8 条列表。"s);
int sizeIn = 0;
for (const auto& rowIn : nums) {
    sizeIn += int(rowIn.size());
    in.check(sizeIn <= 52, "总元素数不能超过 52。"s);
    for (int iIn = 0; iIn < int(rowIn.size()); ++iIn) {
        in.check(-100000000 <= rowIn[iIn] && rowIn[iIn] <= 100000000, "元素绝对值不超过一亿。"s);
        in.check(iIn == 0 || rowIn[iIn - 1] <= rowIn[iIn], "每条列表应非递减。"s);
    }
}
return s.smallestRange(nums);
