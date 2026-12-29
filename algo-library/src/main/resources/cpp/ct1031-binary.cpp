class Solution {
public:
    int guessNumber(int n, function<int(int)> guess) { // @5
        int lo = 1; // @6
        int hi = n; // @7
        while (lo <= hi) { // @8
            int g = lo + (hi - lo) / 2; // @9
            int reply = guess(g); // @10
            if (reply == 0) { // @11
                return g; // @12
            }
            if (reply > 0) { // @14
                lo = g + 1; // @15
            }
            else { // @17
                hi = g - 1; // @18
            }
        }
        return -1; // @21
    }
};
%%
int n=in.range(in.num(),1,2147483647),pick=in.range(in.num(),1,n),calls=0;


return s.guessNumber(n,[&](int g){in.check(1<=g && g<=n && ++calls<=31,"猜测越界或次数过多。");return (pick>g)-(pick<g);});
