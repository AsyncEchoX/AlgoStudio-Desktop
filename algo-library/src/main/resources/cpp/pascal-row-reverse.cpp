class Solution {
public:
    vector<int> getRow(int rowIndex) { // @5
        vector<int> row = vector<int>(); // @6
        row.push_back(1); // @7
        for (int level = 1; level < rowIndex + 1; ++level) { // @8
            row.push_back(1); // @9
            for (int i = level - 1; i > 0; --i) { // @10
                row[i] = row[i] + row[i - 1]; // @11
            }
        }
        return row; // @14
    }
};
%%
auto rowIndex = in.num();
in.check(0 <= rowIndex && rowIndex <= 33, "rowIndex 取值为 0 至 33。"s);
return s.getRow(rowIndex);
