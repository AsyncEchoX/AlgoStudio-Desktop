class Solution {
public:
    int minTime(const vector<int>& time, int m) { // @5
        int n = int(time.size()); // @6
        if (m >= n) { // @7
            return 0; // @8
        }
        int lo = 0; // @10
        int hi = 0; // @11
        for (int x : time) { // @12
            hi += x; // @13
        }
        while (lo < hi) { // @15
            int mid = (lo + hi) / 2; // @16
            int days = 1; // @17
            int sum = 0; // @18
            int peak = 0; // @19
            for (int i = 0; i < n; ++i) { // @20
                sum += time[i]; // @21
                peak = max(peak, time[i]); // @22
                if (sum - peak > mid) { // @23
                    ++days; // @24
                    sum = time[i]; // @25
                    peak = time[i]; // @26
                }
            }
            if (days <= m) { // @29
                hi = mid; // @30
            } else { // @31
                lo = mid + 1; // @32
            }
        }
        return lo; // @35
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,32);
for(int z:a) in.range(z,1,10000);
int b=in.range(in.num(),1,1000);
return s.minTime(a, b);
