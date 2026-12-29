class Solution {
public:
    int countPrimes(int n) { // @5
        vector<bool> composite = vector<bool>(n); // @6
        vector<int> primes = vector<int>(); // @7
        for (int i = 2; i < n; ++i) { // @8
            if (!bool(composite[i])) { // @9
                primes.push_back(i); // @10
            }
            for (int prime : primes) { // @12
                int value = i * prime; // @13
                if (value >= n) { // @14
                    break; // @15
                }
                composite[value] = true; // @17
                if (i % prime == 0) { // @18
                    break; // @19
                }
            }
        }
        return int(primes.size()); // @23
    }
};
%%
auto n = in.num();
in.check(0 <= n && n <= 256, "n 取值为 0 至 256。"s);
return s.countPrimes(n);
