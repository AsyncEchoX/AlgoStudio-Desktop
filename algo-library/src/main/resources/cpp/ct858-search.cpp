class Solution {
public:
    int preimageSizeFZF(int k) { // @5
        long long target = k; // @6
        long long lo = 0; // @7
        long long hi = target; // @8
        while (lo <= hi) { // @9
            long long mid = (lo + hi) / 2; // @10
            long long q = mid; // @11
            long long zeros = 0; // @12
            while (q > 0) { // @13
                zeros += q; // @14
                q /= 5; // @15
            }
            if (zeros == target) { // @17
                return 5; // @18
            }
            if (zeros < target) { // @20
                lo = mid + 1; // @21
            } else { // @22
                hi = mid - 1; // @23
            }
        }
        return 0; // @26
    }
};
%%
int a=in.range(in.num(),0,1000000000);
return s.preimageSizeFZF(a);
