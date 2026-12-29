class Solution {
public:
    bool isUgly(int n) { // @5
        if (n <= 0) { // @6
            return false; // @7
        }
        vector<int> primes = vector<int>{2, 3, 5}; // @9
        for (int prime : primes) { // @10
            while (n % prime == 0) { // @11
                n = n / prime; // @12
            }
        }
        return n == 1; // @15
    }
};
%%
auto n = in.num();
in.check(-2147483648LL <= n && n <= 2147483647, "n 取值为 -2147483648 至 2147483647。"s);
return s.isUgly(n);
