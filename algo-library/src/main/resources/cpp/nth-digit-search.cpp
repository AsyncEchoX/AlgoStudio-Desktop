class Solution {
public:
    int findNthDigit(int n) { // @5
        int left = 1; // @6
        int right = n; // @7
        while (left < right) { // @8
            int mid = left + (right - left) / 2; // @9
            long long total = digitsThrough(mid); // @10
            if (total < n) { // @11
                left = mid + 1; // @12
            } else { // @13
                right = mid; // @14
            }
        }
        long long total = digitsThrough(left); // @17
        while (total > n) { // @18
            left /= 10; // @19
            total -= 1; // @20
        }
        return left % 10; // @22
    }

    long long digitsThrough(int value) { // @25
        long long place = 1LL; // @26
        long long total = 0LL; // @27
        while (place <= value) { // @28
            total += value - place + 1; // @29
            place *= 10; // @30
        }
        return total; // @32
    }
};
%%
auto n = in.num();
in.check(n > 0, "位置必须从 1 开始。"s);
return s.findNthDigit(n);
