class Solution {
public:
    int reachNumber(int target) { // @5
        long long goal = abs(target); // @6
        int steps = int(ceil((sqrt(1 + 8 * goal) - 1) / 2)); // @7
        long long sum = static_cast<long long>(steps) * (steps + 1) / 2; // @8
        int extra = 0; // @9
        if ((sum - goal) % 2 != 0) { // @10
            extra = 1 + steps % 2; // @11
        }
        return steps + extra; // @13
    }
};
%%
int a=in.range(in.num(),-1000000000,1000000000);
in.check(a!=0,"目标不能为零。");
return s.reachNumber(a);
