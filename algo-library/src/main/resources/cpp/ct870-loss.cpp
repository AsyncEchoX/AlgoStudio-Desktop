class Solution {
public:
    int maxVacationDays(const vector<vector<int>>& flights, const vector<vector<int>>& days) { // @5
        int n = int(flights.size()); // @6
        int weeks = int(days[0].size()); // @7
        int states = (weeks + 1) * n; // @8
        vector<int> seen(states); // @9
        priority_queue<int, vector<int>, greater<int>> queue; // @10
        queue.push(0); // @11
        while (!queue.empty()) { // @12
            int key = queue.top(); queue.pop(); // @13
            int id = key % states; // @14
            if (seen[id] == 0) { // @15
                seen[id] = 1; // @16
                int loss = key / states; // @17
                int w = id / n; // @18
                int i = id % n; // @19
                if (w == weeks) { // @20
                    return 7 * weeks - loss; // @21
                }
                for (int j = 0; j < n; ++j) { // @23
                    if (i == j || flights[i][j] == 1) { // @24
                        int cost = loss + 7 - days[j][w]; // @25
                        int code = cost * states + (w + 1) * n + j; // @26
                        queue.push(code); // @27
                    }
                }
            }
        }
        return 0; // @32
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
