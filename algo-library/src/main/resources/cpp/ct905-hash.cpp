class Solution {
public:
    int numberOfBoomerangs(const vector<vector<int>>& points) { // @5
        int n = points.size(); // @6
        int ans = 0; // @7
        for (int i=0;i<n;i++) { // @8
            unordered_map<int,int> freq; // @9
            for (int j=0;j<n;j++) { // @10
                int dx = points[i][0]-points[j][0]; // @11
                int dy = points[i][1]-points[j][1]; // @12
                int d = dx*dx+dy*dy; // @13
                int old = freq[d]; // @14
                ans += 2*old; // @15
                freq[d] = old+1; // @16
            }
        }
        return ans; // @19
    }
};
%%
auto a=in.grid();
in.check(a.size()>=1 && a.size()<=12,"输入 1 至 12 个点。");
set<vector<int>> seen;
for(auto& p:a){ in.check(p.size()==2 && seen.insert(p).second,"每点两个坐标且不能重复。");
for(int v:p) in.range(v,-10000,10000);
} return s.numberOfBoomerangs(a);
