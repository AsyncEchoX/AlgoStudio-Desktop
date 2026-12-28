class Solution {
public:
    int climbStairs(int n) { // @5
        vector<int> memo(n + 1); // @6
        int ways = count(n, memo); // @7
        return ways; // @8
    }
    int count(int i, vector<int>& memo) { // @10
        if (i <= 1) { // @11
            memo[i] = 1; // @12
        } else if (memo[i] == 0) { // @13
            int left = count(i - 1, memo); // @14
            int right = count(i - 2, memo); // @15
            memo[i] = left + right; // @16
        }
        return memo[i]; // @18
    }
};
%%
return s.climbStairs(in.range(in.num(), 0, 45));
