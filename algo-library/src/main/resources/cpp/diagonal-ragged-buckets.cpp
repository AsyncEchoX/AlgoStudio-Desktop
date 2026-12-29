class Solution {
public:
    vector<int> findDiagonalOrder(vector<vector<int>>& nums) { // @5
        vector<vector<int>> buckets = vector<vector<int>>(); // @6
        for (int i = 0; i < int(nums.size()); ++i) { // @7
            for (int j = 0; j < int(nums[i].size()); ++j) { // @8
                int key = i + j; // @9
                if (key == int(buckets.size())) { // @10
                    buckets.push_back(vector<int>()); // @11
                }
                buckets[key].push_back(nums[i][j]); // @13
            }
        }
        vector<int> result = vector<int>(); // @16
        for (const auto& group : buckets) { // @17
            for (int p = int(group.size()) - 1; p > -1; --p) { // @18
                result.push_back(group[p]); // @19
            }
        }
        return result; // @22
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
in.check(0 <= int(nums.size()) && int(nums.size()) <= 10, "矩阵行数超出范围。"s);
for (const auto& rowCheck : nums) {
    in.check(1 <= int(rowCheck.size()) && int(rowCheck.size()) <= 10, "矩阵列数超出范围。"s);
    for (int cell : rowCheck) {
        in.check(-10000 <= cell && cell <= 10000, "请检查矩阵中的值。"s);
    }
}
return s.findDiagonalOrder(nums);
