class Solution {
public:
    int maxVacationDays(const vector<vector<int>>& flights, const vector<vector<int>>& days) { // @5
        int n = int(flights.size()); // @6
        int weeks = int(days[0].size()); // @7
        vector<int> prev(n); // @8
        fill(prev.begin(), prev.end(), -1); // @9
        prev[0] = 0; // @10
        for (int w = 0; w < weeks; ++w) { // @11
            vector<int> next(n); // @12
            fill(next.begin(), next.end(), -1); // @13
            for (int i = 0; i < n; ++i) { // @14
                if (prev[i] >= 0) { // @15
                    for (int j = 0; j < n; ++j) { // @16
                        if (i == j || flights[i][j] == 1) { // @17
                            next[j] = max(next[j], prev[i] + days[j][w]); // @18
                        }
                    }
                }
            }
            prev = next; // @23
        }
        int best = 0; // @25
        for (int i = 0; i < n; ++i) { // @26
            best = max(best, prev[i]); // @27
        }
        return best; // @29
    }
};
%%
auto f=in.grid();
auto d=in.grid();
int n=in.range(int(f.size()),1,10);
in.range(int(f[0].size()),n,n);
in.range(int(d.size()),n,n);
in.range(int(d[0].size()),1,16);
for(int i=0;i<n;++i){
    in.check(f[i][i]==0,"航班对角线应为零。");
    for(int v:f[i]) in.range(v,0,1);
    for(int v:d[i]) in.range(v,0,7);
}
return s.maxVacationDays(f,d);
