class Solution {
public:
    vector<int> smallestRange(vector<vector<int>>& nums) { // @5
        priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>> heap = priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>>(); // @6
        int high = nums[0][0]; // @7
        for (int i = 0; i < int(nums.size()); ++i) { // @8
            int value = nums[i][0]; // @9
            high = std::max(high, value); // @10
            heap.push(vector<int>{value, i, 0}); // @11
        }
        int bestLeft = heap.top()[0]; // @13
        int bestRight = high; // @14
        while (int(heap.size()) > 0) { // @15
            vector<int> item = heap.top(); // @16
            heap.pop(); // @17
            int low = item[0]; // @18
            if (high - low < bestRight - bestLeft) { // @19
                bestLeft = low; // @20
                bestRight = high; // @21
            }
            int row = item[1]; // @23
            int pos = item[2] + 1; // @24
            if (pos == int(nums[row].size())) { // @25
                break; // @26
            }
            int nextValue = nums[row][pos]; // @28
            high = std::max(high, nextValue); // @29
            heap.push(vector<int>{nextValue, row, pos}); // @30
        }
        return vector<int>{bestLeft, bestRight}; // @32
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
