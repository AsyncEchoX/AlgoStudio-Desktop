class Solution {
public:
    int guessNumber(int n, function<int(int)> guess) { // @5
        int prefix = 0; // @6
        int bit = 1 << 30; // @7
        while (bit > 0) { // @8
            int g = prefix + bit; // @9
            if (g <= n) { // @10
                int reply = guess(g); // @11
                if (reply == 0) { // @12
                    return g; // @13
                }
                if (reply > 0) { // @15
                    prefix = g; // @16
                }
            }
            bit >>= 1; // @19
        }
        return -1; // @21
    }
};
%%
int n=in.range(in.num(),1,2147483647),pick=in.range(in.num(),1,n),calls=0;


return s.guessNumber(n,[&](int g){in.check(1<=g && g<=n && ++calls<=31,"猜测越界或次数过多。");return (pick>g)-(pick<g);});
