class Solution {
public:
    int kthFactor(int n, int k) { // @5
        int d = 1; // @6
        int count = 0; // @7
        while (d <= n) { // @8
            int remainder = n % d; // @9
            if (remainder == 0) { // @10
                ++count; // @11
                if (count == k) { // @12
                    return d; // @13
                }
            }
            ++d; // @16
        }
        return -1; // @18
    }
};
%%
int a=in.range(in.num(),1,1000);
int b=in.range(in.num(),1,1000);
return s.kthFactor(a, b);
