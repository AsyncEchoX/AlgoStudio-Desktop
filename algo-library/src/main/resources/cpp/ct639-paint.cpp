class Solution {
public:
    vector<vector<int>> floodFill(vector<vector<int>>& image, int sr, int sc, int color) { // @5
        int m = int(image.size()); // @6
        int n = int(image[0].size()); // @7
        int old = image[sr][sc]; // @8
        if (old == color) { // @9
            return image; // @10
        }
        vector<int> delta = {-1, 0, 1, 0, -1}; // @12
        deque<int> q; // @13
        image[sr][sc] = color; // @14
        q.push_back(sr * n + sc); // @15
        while (!q.empty()) { // @16
            int id = q.front(); q.pop_front(); // @17
            int r = id / n; // @18
            int c = id % n; // @19
            for (int d = 0; d < 4; ++d) { // @20
                int u = r + delta[d]; // @21
                int v = c + delta[d + 1]; // @22
                if (u >= 0 && u < m && v >= 0 && v < n) { // @23
                    if (image[u][v] == old) { // @24
                        image[u][v] = color; // @25
                        q.push_back(u * n + v); // @26
                    }
                }
            }
        }
        return image; // @31
    }
};
%%
auto a=in.grid();
in.check(!a.empty() && a.size()<=5 && a[0].size()<=5,"图像尺寸无效。");
for(auto row:a) for(int x:row) in.range(x,0,99);
int r=in.range(in.num(),0,a.size()-1), c=in.range(in.num(),0,a[0].size()-1);
int k=in.range(in.num(),0,99);
return s.floodFill(a,r,c,k);
