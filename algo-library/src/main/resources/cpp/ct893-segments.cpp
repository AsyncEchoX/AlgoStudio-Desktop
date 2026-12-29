class Solution {
public:
    bool isSelfCrossing(vector<int>& distance) { // @5
        int n = int(distance.size()); // @6
        vector<int> dx = {0,-1,0,1}; // @7
        vector<long long> x(n + 1); // @8
        vector<int> dy = {1,0,-1,0}; // @9
        vector<long long> y(n + 1); // @10
        for (int i = 0; i < n; ++i) { // @11
            x[i + 1] = x[i] + dx[i % 4] * distance[i]; // @12
            y[i + 1] = y[i] + dy[i % 4] * distance[i]; // @13
            for (int j = 0; j < i - 1; ++j) { // @14
                long long mini = min(x[i], x[i + 1]); // @15
                long long maxi = max(x[i], x[i + 1]); // @16
                long long minj = min(x[j], x[j + 1]); // @17
                long long maxj = max(x[j], x[j + 1]); // @18
                bool hitX = max(mini, minj) <= min(maxi, maxj); // @19
                long long miniY = min(y[i], y[i + 1]); // @20
                long long maxiY = max(y[i], y[i + 1]); // @21
                long long minjY = min(y[j], y[j + 1]); // @22
                long long maxjY = max(y[j], y[j + 1]); // @23
                bool hitY = max(miniY, minjY) <= min(maxiY, maxjY); // @24
                if (hitX && hitY) { // @25
                    return true; // @26
                }
            }
        }
        return false; // @30
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=32,"数据尺寸无效。");
for(int x:a) in.range(x,1,2147483647);
return s.isSelfCrossing(a);
