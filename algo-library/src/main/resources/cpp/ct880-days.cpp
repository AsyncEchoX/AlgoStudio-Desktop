class Solution {
public:
    int minTime(const vector<int>& time, int m) { // @5
        int n = int(time.size()); // @6
        if (m >= n) { // @7
            return 0; // @8
        }
        int inf = 1000000000; // @10
        vector<int> prev(n + 1); // @11
        fill(prev.begin(), prev.end(), inf); // @12
        prev[0] = 0; // @13
        for (int d = 1; d <= m; ++d) { // @14
            vector<int> cur(n + 1); // @15
            fill(cur.begin(), cur.end(), inf); // @16
            for (int i = d; i <= n; ++i) { // @17
                int sum = 0; // @18
                int peak = 0; // @19
                for (int j = i - 1; j >= d - 1; --j) { // @20
                    sum += time[j]; // @21
                    peak = max(peak, time[j]); // @22
                    int cost = max(prev[j], sum - peak); // @23
                    cur[i] = min(cur[i], cost); // @24
                }
            }
            prev = cur; // @27
        }
        return prev[n]; // @29
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,32);
for(int z:a) in.range(z,1,10000);
int b=in.range(in.num(),1,1000);
return s.minTime(a, b);
