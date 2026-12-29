class Solution {
public:
    int minOperations(int n) { // @5
        int k = n / 2; // @6
        int other = n - k; // @7
        int ans = k * other; // @8
        return ans; // @9
    }
};
%%
int n=in.range(in.num(),1,10000);
return s.minOperations(n);
