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
        vector<int> freq(256); // @13
        for (auto& p : data) { // @14
            int x = p[0]; // @15
            int weight = p[1]; // @16
            low = min(low, x); // @17
            high = max(high, x); // @18
            total += weight; // @19
            sum += (long long) x * weight; // @20
            if (weight > peak) { // @21
                peak = weight; // @22
                mode = x; // @23
            }
            freq[x] = weight; // @25
        }
        double mean = 1.0 * sum / total; // @27
        int left = (total - 1) / 2; // @28
        int right = total / 2; // @29
        int seen = 0; // @30
        int a = 0; // @31
        int b = 0; // @32
        for (int x = low; x < high + 1; ++x) { // @33
            int end = seen + freq[x]; // @34
            if (seen <= left && left < end) { // @35
                a = x; // @36
            }
            if (seen <= right && right < end) { // @38
                b = x; // @39
            }
            seen = end; // @41
        }
        double median = (a + b) / 2.0; // @43
        return {double(low), double(high), mean, median, double(mode)}; // @44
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
