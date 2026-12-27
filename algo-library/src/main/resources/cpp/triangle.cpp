class Solution {
public:
    vector<vector<int>> generate(int numRows) { // @5
        vector<vector<int>> ans; // @6
        for (int r = 0; r < numRows; ++r) { // @7
            vector<int> row; // @8 每行新建自己的存储
            for (int c = 0; c <= r; ++c) { // @9
                int value = 1; // @10
                if (c > 0 && c < r) { // @11
                    const auto& prev = ans[r - 1]; // @12 通过常量引用读取上一行，避免每格都复制整行
                    value = prev[c - 1] + prev[c]; // @13
                }
                row.push_back(value); // @15
            }
            ans.push_back(move(row)); // @17 将这一行交给结果容器
        }
        return ans; // @19
    }
};
%%
return s.generate(in.range(in.num(), 0, 30));
