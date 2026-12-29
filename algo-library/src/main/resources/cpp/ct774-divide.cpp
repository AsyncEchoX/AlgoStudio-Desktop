class Solution {
public:
    int reachNumber(int target) { // @5
        long long goal = abs(target); // @6
        int best = 50004; // @7
        for (int r = 0; r < 4; ++r) { // @8
            int parity = (r * (r + 1) / 2) % 2; // @9
            if (parity == goal % 2) { // @10
                int lo = 0; // @11
                int hi = min(abs(target), 12500); // @12
                while (lo < hi) { // @13
                    int mid = (lo + hi) / 2; // @14
                    long long steps = 4 * mid + r; // @15
                    long long sum = steps * (steps + 1) / 2; // @16
                    if (sum >= goal) { // @17
                        hi = mid; // @18
                    } else { // @19
                        lo = mid + 1; // @20
                    }
                }
                best = min(best, 4 * lo + r); // @23
            }
        }
        return best; // @26
    }
};
%%
int a=in.range(in.num(),-1000000000,1000000000);
in.check(a!=0,"目标不能为零。");
return s.reachNumber(a);
