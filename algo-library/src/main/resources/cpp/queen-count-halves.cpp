class Solution {
public:
    int totalNQueens(int n) { // @5
        int half = n / 2; // @6
        vector<int> path = vector<int>(); // @7
        int total = 0; // @8
        for (int col = 0; col < half; ++col) { // @9
            int bit = 1 << col; // @10
            path.push_back(col); // @11
            int count = search(n, bit, bit << 1, bit >> 1, path); // @12
            path.pop_back(); // @13
            total += 2 * count; // @14
        }
        if (n % 2 == 1) { // @16
            int bit = 1 << half; // @17
            path.push_back(half); // @18
            int middle = search(n, bit, bit << 1, bit >> 1, path); // @19
            path.pop_back(); // @20
            total += middle; // @21
        }
        return total; // @23
    }

    int search(int n, int cols, int rising, int falling, vector<int>& path) { // @26
        int full = (1 << n) - 1; // @27
        if (cols == full) { // @28
            return 1; // @29
        }
        int free = full & ~((cols | rising) | falling); // @31
        int total = 0; // @32
        while (free != 0) { // @33
            int bit = free & -free; // @34
            free -= bit; // @35
            int col = __builtin_popcount((unsigned) (bit - 1)); // @36
            path.push_back(col); // @37
            int count = search(n, cols | bit, (rising | bit) << 1, (falling | bit) >> 1, path); // @38
            path.pop_back(); // @39
            total += count; // @40
        }
        return total; // @42
    }
};
%%
auto n = in.num();
in.check(1 <= n && n <= 9, "n 取值为 1 至 9。"s);
return s.totalNQueens(n);
