class Solution {
public:
    double minmaxGasDist(vector<int>& stations, int k) { // @5
        int n = int(stations.size()); // @6
        long long unit = 10000000; // @7
        long long lo = 1; // @8
        long long hi = unit * (stations[n - 1] - stations[0]); // @9
        while (lo < hi) { // @10
            long long mid = (lo + hi) / 2; // @11
            long long need = 0; // @12
            for (int i = 1; i < n; ++i) { // @13
                long long length = unit * (stations[i] - stations[i - 1]); // @14
                need += (length - 1) / mid; // @15
            }
            if (need > k) { // @17
                lo = mid + 1; // @18
            }
            else { // @20
                hi = mid; // @21
            }
        }
        return lo / 10000000.0; // @24
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=2 && int(a.size())<=20,"数据尺寸无效。");
for(int x:a) in.range(x,0,100000000);
int k=in.range(in.num(),1,60);
for(int i=1;i<int(a.size());i++)in.check(a[i-1]<a[i],"位置必须严格递增。");
return s.minmaxGasDist(a,k);
