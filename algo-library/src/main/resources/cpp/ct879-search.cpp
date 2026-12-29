class Solution {
public:
    vector<double> sampleStats(vector<vector<int>>& data) { // @5
        int n = int(data.size()); // @6
        int low = 256; // @7
        int high = -1; // @8
        int mode = 0; // @9
        int peak = 0; // @10
        int total = 0; // @11
        long long sum = 0; // @12
        for (auto& p : data) { // @13
            int x = p[0]; // @14
            int weight = p[1]; // @15
            low = min(low, x); // @16
            high = max(high, x); // @17
            total += weight; // @18
            sum += (long long) x * weight; // @19
            if (weight > peak) { // @20
                peak = weight; // @21
                mode = x; // @22
            }
        }
        double mean = 1.0 * sum / total; // @25
        int middle = 0; // @26
        for (int i = 0; i < 2; ++i) { // @27
            int rank = (total + 1 + i) / 2; // @28
            int lo = low; // @29
            int hi = high; // @30
            while (lo < hi) { // @31
                int mid = (lo + hi) / 2; // @32
                int below = 0; // @33
                for (auto& p : data) { // @34
                    if (p[0] <= mid) { // @35
                        below += p[1]; // @36
                    }
                }
                if (below >= rank) { // @39
                    hi = mid; // @40
                }
                else { // @42
                    lo = mid + 1; // @43
                }
            }
            middle += lo; // @46
        }
        double median = middle / 2.0; // @48
        return {double(low), double(high), mean, median, double(mode)}; // @49
    }
};
%%
auto a=in.grid();
in.check(int(a.size())>=1 && int(a.size())<=128 && (int(a.size())==0 || int(a[0].size())==2),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,0,1000000000);

long long total=0;int best=0,modes=0;bool seen[256]={};
for(auto& p:a){int x=in.range(p[0],0,255),f=in.range(p[1],1,1000000000);in.check(!seen[x],"值重复。");seen[x]=true;total+=f;if(f>best){best=f;modes=0;}if(f==best)modes++;}







in.check(total <= 1000000000 && modes == 1,"总频数越界或众数不唯一。");
return s.sampleStats(a);
