class Solution {
public:
    vector<vector<int>> generate(int numRows) { // @5
        vector<vector<int>> answer = vector<vector<int>>(); // @6
        for (int r = 0; r < numRows; ++r) { // @7
            vector<int> row = vector<int>(); // @8
            long long value = static_cast<long long>(1); // @9
            for (int c = 0; c < r + 1; ++c) { // @10
                row.push_back(static_cast<int>(value)); // @11
                value = value * (r - c) / (c + 1); // @12
            }
            answer.push_back(row); // @14
        }
        return answer; // @16
    }
};
%%
auto numRows = in.num();
in.check(0 <= numRows && numRows <= 30, "numRows 取值为 0 至 30。"s);
return s.generate(numRows);
