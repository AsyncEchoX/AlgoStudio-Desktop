class Solution {
public:
    int findKthNumber(int m, int n, int k) { // @5
        int limit = m * n; // @6
        int left = 1; // @7
        int right = limit; // @8
        while (left < right) { // @9
            int mid = left + (right - left) / 2; // @10
            int count = 0; // @11
            for (int i = 1; i <= m; ++i) { // @12
                int add = min(n, mid / i); // @13
                count += add; // @14
            }
            if (count >= k) { // @16
                right = mid; // @17
            } else { // @18
                left = mid + 1; // @19
            }
        }
        return left; // @22
    }
};
%%
int a=in.range(in.num(),1,16);
int b=in.range(in.num(),1,16);
int c=in.range(in.num(),1,256);
in.range(c,1,a*b);
return s.findKthNumber(a, b, c);
