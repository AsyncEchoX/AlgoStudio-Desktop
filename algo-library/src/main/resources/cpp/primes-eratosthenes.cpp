class Solution {
public:
    int countPrimes(int n) { // @5
        vector<bool> composite = vector<bool>(n); // @6
        int total = 0; // @7
        for (int i = 2; i < n; ++i) { // @8
            if (bool(composite[i])) { // @9
                continue; // @10
            }
            total += 1; // @12
            int start = i * i; // @13
            for (int j = start; j < n; j += i) { // @14
                composite[j] = true; // @15
            }
        }
        return total; // @18
    }
};
%%
auto n = in.num();
in.check(0 <= n && n <= 256, "n 取值为 0 至 256。"s);
return s.countPrimes(n);
