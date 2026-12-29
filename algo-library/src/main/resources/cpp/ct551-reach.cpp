class Solution {
public:
    int videoStitching(const vector<vector<int>>& clips, int time) { // @5
        vector<int> reach(time); // @6
        for (const auto& clip : clips) { // @7
            if (clip[0] < time) { // @8
                int start = clip[0]; // @9
                reach[start] = max(reach[start], clip[1]); // @10
            }
        }
        int used = 0, end = 0, far = 0; // @13
        for (int i = 0; i < time; ++i) { // @14
            far = max(far, reach[i]); // @15
            if (i == end) { // @16
                if (far <= end) { // @17
                    return -1; // @18
                }
                end = far; // @20
                ++used; // @21
            }
        }
        return used; // @24
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,24);
in.range(int(a[0].size()),2,2);
for(const auto& row:a) for(int v:row) in.range(v,0,40);
for(const auto& row:a) in.check(row[0]<=row[1],"起点不能晚于终点。");
int k=in.range(in.num(),1,40);
return s.videoStitching(a, k);
