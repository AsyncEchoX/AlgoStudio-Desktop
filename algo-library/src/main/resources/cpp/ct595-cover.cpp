class Solution {
public:
    int findNthDigit(int n) { // @5
        long long left = 0, right = n; // @6
        long long value = 0, extra = 0; // @7
        while (left <= right) { // @8
            long long mid = left + (right - left) / 2; // @9
            long long count = 1; // @10
            long long p = 1; // @11
            while (p <= mid) { // @12
                count += mid - p + 1; // @13
                p *= 10; // @14
            }
            if (count > n) { // @16
                value = mid; // @17
                extra = count - 1 - n; // @18
                right = mid - 1; // @19
            } else { // @20
                left = mid + 1; // @21
            }
        }
        while (extra > 0) { // @24
            value /= 10; // @25
            --extra; // @26
        }
        return int(value % 10); // @28
    }
};
%%
return s.findNthDigit(in.range(in.num(),0,2147483647));
