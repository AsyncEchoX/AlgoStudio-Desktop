class Solution {
public:
    int climbStairs(int n) { // @5
        int previous = 0, current = 1; // @6
        for (int i = 1; i <= n; i++) { // @7
            int next = previous + current; // @8
            previous = current; // @9
            current = next; // @10
        }
        return current; // @12
    }
};
%%
return s.climbStairs(in.range(in.num(), 0, 45));
