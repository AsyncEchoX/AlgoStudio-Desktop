class Solution {
public:
    int numMusicPlaylists(int n, int goal, int k) { // @5
        int mod = 1000000007; // @6
        vector<long long> ways(n + 1); // @7
        ways[0] = 1; // @8
        for (int size = 1; size <= goal; ++size) { // @9
            int top = min(size, n); // @10
            for (int j = top; j >= 1; --j) { // @11
                long long fresh = ways[j - 1] * (n - j + 1); // @12
                long long old = ways[j] * max(0, j - k); // @13
                ways[j] = (fresh + old) % mod; // @14
            }
            ways[0] = 0; // @16
        }
        return int(ways[n]); // @18
    }
};
%%
int a=in.range(in.num(),1,100);
int b=in.range(in.num(),1,100);
int c=in.range(in.num(),0,99);
in.check(a<=b && c<a,"请核对播放长度和最小间隔。");
return s.numMusicPlaylists(a, b, c);
