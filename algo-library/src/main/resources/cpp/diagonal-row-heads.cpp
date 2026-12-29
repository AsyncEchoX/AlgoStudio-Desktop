class Solution {
public:
    vector<int> findDiagonalOrder(vector<vector<int>>& nums) { // @5
        vector<int> ans = vector<int>(); // @6
        deque<vector<int>> queue = deque<vector<int>>(); // @7
        if (int(nums.size()) > 0) { // @8
            queue.push_back(vector<int>{0, 0}); // @9
        }
        while (int(queue.size()) > 0) { // @11
            vector<int> cell = queue.front(); // @12
            queue.pop_front(); // @13
            int row = cell[0]; // @14
            int col = cell[1]; // @15
            ans.push_back(nums[row][col]); // @16
            if (col == 0 && row + 1 < int(nums.size())) { // @17
                queue.push_back(vector<int>{row + 1, 0}); // @18
            }
            if (col + 1 < int(nums[row].size())) { // @20
                queue.push_back(vector<int>{row, col + 1}); // @21
            }
        }
        return ans; // @24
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
