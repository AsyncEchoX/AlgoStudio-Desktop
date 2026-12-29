class Solution {
public:
    double minmaxGasDist(vector<int>& stations, int k) { // @5
        int n = int(stations.size()); // @6
        long long unit = 10000000; // @7
        int m = n - 1; // @8
        vector<int> gap(m); // @9
        vector<int> parts(m); // @10
        for (int i = 0; i < m; ++i) { // @11
            gap[i] = stations[i + 1] - stations[i]; // @12
            parts[i] = 1; // @13
        }
        int best = 0; // @15
        for (int step = 0; step < k + 1; ++step) { // @16
            best = 0; // @17
            for (int i = 1; i < m; ++i) { // @18
                if (1LL * gap[i] * parts[best] > 1LL * gap[best] * parts[i]) { // @19
                    best = i; // @20
                }
            }
            if (step < k) { // @23
                parts[best] += 1; // @24
            }
        }
        long long ticks = (unit * gap[best] + parts[best] - 1) / parts[best]; // @27
        return ticks / 10000000.0; // @28
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=2 && int(a.size())<=20,"数据尺寸无效。");
for(int x:a) in.range(x,0,100000000);
int k=in.range(in.num(),1,60);
for(int i=1;i<int(a.size());i++)in.check(a[i-1]<a[i],"位置必须严格递增。");
return s.minmaxGasDist(a,k);
