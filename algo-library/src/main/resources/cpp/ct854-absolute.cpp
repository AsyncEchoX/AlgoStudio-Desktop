class Solution {
public:
    int maximum(int a, int b) { // @5
        long long delta = (long long) a - b; // @6
        long long sum = (long long) a + b; // @7
        long long distance = abs(delta); // @8
        return int((sum + distance) / 2); // @9
    }
};
%%
int a=in.num(), b=in.num();
return s.maximum(a,b);
