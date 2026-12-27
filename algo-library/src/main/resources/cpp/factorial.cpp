class Solution {
public:
    long long factorial(int n) { // @5 64 位整数能精确存放 0! 到 20!
        if (n == 0) { // @6
            return 1LL; // @7 空乘积为 1
        }
        long long smaller = factorial(n - 1); // @9
        long long result = n * smaller; // @10
        return result; // @11
    }
};
%%
return s.factorial(in.range(in.num(), 0, 20));
