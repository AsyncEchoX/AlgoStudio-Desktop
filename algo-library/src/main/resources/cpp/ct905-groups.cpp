class Solution {
public:
    int numberOfBoomerangs(const vector<vector<int>>& points) { // @5
        int n = points.size(); // @6
        int ans = 0; // @7
        for (int i=0;i<n;i++) { // @8
            vector<int> a(n); // @9
            for (int j=0;j<n;j++) { // @10
                int dx = points[i][0]-points[j][0]; // @11
                int dy = points[i][1]-points[j][1]; // @12
                int d = dx*dx+dy*dy; // @13
                a[j] = d; // @14
            }
            sort(a.begin(),a.end()); // @16
            int l = 0; // @17
            while (l<n) { // @18
                int r = l+1; // @19
                while (r<n && a[r]==a[l]) { // @20
                    r++; // @21
                }
                int k = r-l; // @23
                ans += k*(k-1); // @24
                l = r; // @25
            }
        }
        return ans; // @28
    }
};
%%
auto a=in.grid();
in.check(a.size()>=1 && a.size()<=12,"输入 1 至 12 个点。");
set<vector<int>> seen;
for(auto& p:a){ in.check(p.size()==2 && seen.insert(p).second,"每点两个坐标且不能重复。");
for(int v:p) in.range(v,-10000,10000);
} return s.numberOfBoomerangs(a);
