class Solution {
public:
    int scheduleCourse(const vector<vector<int>>& courses) { // @5
        int n = int(courses.size()); // @6
        vector<vector<int>> a = courses; // @7
        stable_sort(a.begin(), a.end(), [](const auto& x, const auto& y) { return x[1] < y[1]; }); // @8
        int inf = 1000000000; // @9
        vector<int> finish(n + 1); // @10
        fill(finish.begin(), finish.end(), inf); // @11
        finish[0] = 0; // @12
        for (int i = 0; i < n; ++i) { // @13
            for (int k = i; k >= 0; --k) { // @14
                int end = finish[k] + a[i][0]; // @15
                if (end <= a[i][1]) { // @16
                    finish[k + 1] = min(finish[k + 1], end); // @17
                }
            }
        }
        int best = n; // @21
        while (finish[best] == inf) { // @22
            --best; // @23
        }
        return best; // @25
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,48);
in.range(int(a[0].size()),2,2);
for(const auto& row:a) for(int v:row) in.range(v,1,10000);
return s.scheduleCourse(a);
