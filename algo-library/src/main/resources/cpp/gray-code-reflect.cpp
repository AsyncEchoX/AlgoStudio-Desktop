class Solution {
public:
    vector<int> grayCode(int n) { // @5
        vector<int> result = vector<int>(); // @6
        result.push_back(0); // @7
        for (int bit = 0; bit < n; ++bit) { // @8
            int high = 1 << bit; // @9
            for (int i = int(result.size()) - 1; i > -1; --i) { // @10
                int value = result[i] | high; // @11
                result.push_back(value); // @12
            }
        }
        return result; // @15
    }
};
%%
auto n = in.num();
in.check(1 <= n && n <= 7, "n 取值为 1 至 7。"s);
return s.grayCode(n);
