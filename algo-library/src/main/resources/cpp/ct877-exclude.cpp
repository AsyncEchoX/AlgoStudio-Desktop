class Solution {
public:
    int numMusicPlaylists(int n, int goal, int k) { // @5
        int mod = 1000000007; // @6
        vector<long long> choose(n + 1); // @7
        choose[0] = 1; // @8
        for (int i = 1; i <= n; ++i) { // @9
            for (int j = i; j >= 1; --j) { // @10
                choose[j] = (choose[j] + choose[j - 1]) % mod; // @11
            }
        }
        long long total = 0; // @14
        for (int used = 1; used <= n; ++used) { // @15
            long long ways = choose[used]; // @16
            for (int i = 0; i < goal; ++i) { // @17
                int available = max(0, used - min(i, k)); // @18
                ways = ways * available % mod; // @19
            }
            if ((n - used) % 2 == 0) { // @21
                total = (total + ways) % mod; // @22
            } else { // @23
                total = (total + mod - ways) % mod; // @24
            }
        }
        return int(total); // @27
    }
};
%%
int a=in.range(in.num(),1,100);
int b=in.range(in.num(),1,100);
int c=in.range(in.num(),0,99);
in.check(a<=b && c<a,"请核对播放长度和最小间隔。");
return s.numMusicPlaylists(a, b, c);
