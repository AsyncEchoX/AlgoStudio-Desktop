class Solution {
public:
    int scheduleCourse(const vector<vector<int>>& courses) { // @5
        int n = int(courses.size()); // @6
        vector<vector<int>> a = courses; // @7
        stable_sort(a.begin(), a.end(), [](const auto& x, const auto& y) { return x[1] < y[1]; }); // @8
        priority_queue<int> chosen; // @9
        int elapsed = 0; // @10
        for (int i = 0; i < n; ++i) { // @11
            int duration = a[i][0]; // @12
            chosen.push(duration); // @13
            elapsed += duration; // @14
            if (elapsed > a[i][1]) { // @15
                int removed = chosen.top(); chosen.pop(); // @16
                elapsed -= removed; // @17
            }
        }
        return int(chosen.size()); // @20
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,48);
in.range(int(a[0].size()),2,2);
for(const auto& row:a) for(int v:row) in.range(v,1,10000);
return s.scheduleCourse(a);
