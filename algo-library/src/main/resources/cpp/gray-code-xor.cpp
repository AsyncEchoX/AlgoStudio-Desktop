class Solution {
public:
    vector<int> grayCode(int n) { // @5
        vector<int> result = vector<int>(); // @6
        int size = 1 << n; // @7
        for (int i = 0; i < size; ++i) { // @8
            int value = i ^ i >> 1; // @9
            result.push_back(value); // @10
        }
        return result; // @12
    }
};
%%
auto n = in.num();
in.check(1 <= n && n <= 7, "n 取值为 1 至 7。"s);
return s.grayCode(n);
