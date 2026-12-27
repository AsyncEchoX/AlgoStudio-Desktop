class Solution {
public:
    int fib(int n) { // @5
        vector<int> memo(n + 1, -1); // @6,7 负数标记尚未计算的项
        memo[0] = 0; // @8
        if (n >= 1) { // @9
            memo[1] = 1; // @10
        }
        int result = calc(n, memo); // @12
        return result; // @13
    }
private:
    int calc(int i, vector<int>& memo) { // @16 引用传参，所有分支读写同一缓存
        if (memo[i] >= 0) { // @17
            return memo[i]; // @18
        }
        int a = calc(i - 1, memo); // @20
        int b = calc(i - 2, memo); // @21
        memo[i] = a + b; // @22
        return memo[i]; // @23
    }
};
%%
return s.fib(in.range(in.num(), 0, 30));
