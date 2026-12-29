class Solution {
public:
    int maximum(int a, int b) { // @5
        long long delta = (long long) a - b; // @6
        long long bit = (delta >> 63) & 1; // @7
        long long value = a * (1 - bit) + b * bit; // @8
        return int(value); // @9
    }
};
%%
int a=in.num(), b=in.num();
return s.maximum(a,b);
