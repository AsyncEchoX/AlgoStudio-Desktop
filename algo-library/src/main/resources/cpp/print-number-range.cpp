class Solution {
public:
    vector<int> printNumbers(int n) { // @5
        int limit = 1; // @6
        for (int i = 0; i < n; ++i) { // @7
            limit *= 10; // @8
        }
        vector<int> sequenceOut = vector<int>(); // @10
        for (int value = 1; value < limit; ++value) { // @11
            sequenceOut.push_back(value); // @12
        }
        return sequenceOut; // @14
    }
};
%%
auto n = in.num();
in.check(1 <= n && n <= 3, "n 取值为 1 至 3。"s);
return s.printNumbers(n);
