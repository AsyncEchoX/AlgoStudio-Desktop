class Solution {
public:
    int minOperations(int n) { // @5
        int half = n / 2; // @6
        int ans = 0; // @7
        for (int i = 0; i < half; ++i) { // @8
            int value = 2 * i + 1; // @9
            int gap = n - value; // @10
            ans += gap; // @11
        }
        return ans; // @13
    }
};
%%
int n=in.range(in.num(),1,10000);
return s.minOperations(n);
