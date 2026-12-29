class Solution {
public:
    int findKthNumber(int m, int n, int k) { // @5
        int limit = m * n; // @6
        vector<int> freq(limit + 1); // @7
        for (int i = 1; i <= m; ++i) { // @8
            for (int j = 1; j <= n; ++j) { // @9
                int x = i * j; // @10
                ++freq[x]; // @11
            }
        }
        int count = 0; // @14
        int value = 1; // @15
        while (count + freq[value] < k) { // @16
            count += freq[value]; // @17
            ++value; // @18
        }
        return value; // @20
    }
};
%%
int a=in.range(in.num(),1,16);
int b=in.range(in.num(),1,16);
int c=in.range(in.num(),1,256);
in.range(c,1,a*b);
return s.findKthNumber(a, b, c);
