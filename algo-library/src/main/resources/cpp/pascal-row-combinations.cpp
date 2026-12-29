class Solution {
public:
    vector<int> getRow(int rowIndex) { // @5
        vector<int> result = vector<int>(); // @6
        long long current = 1LL; // @7
        result.push_back(1); // @8
        for (int k = 1; k < rowIndex + 1; ++k) { // @9
            current = current * (rowIndex - k + 1) / k; // @10
            result.push_back(static_cast<int>(current)); // @11
        }
        return result; // @13
    }
};
%%
auto rowIndex = in.num();
in.check(0 <= rowIndex && rowIndex <= 33, "rowIndex 取值为 0 至 33。"s);
return s.getRow(rowIndex);
