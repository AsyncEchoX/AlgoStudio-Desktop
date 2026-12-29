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
        vector<vector<int>> mask(m, vector<int>(n)); // @13
        mask[sr][sc] = 1; // @14
        bool changed = true; // @15
        while (changed) { // @16
            changed = false; // @17
            for (int r = 0; r < m; ++r) { // @18
                for (int c = 0; c < n; ++c) { // @19
                    if (mask[r][c] == 1) { // @20
                        for (int d = 0; d < 4; ++d) { // @21
                            int u = r + delta[d]; // @22
                            int v = c + delta[d + 1]; // @23
                            if (u >= 0 && u < m && v >= 0 && v < n) { // @24
                                if (image[u][v] == old && mask[u][v] == 0) { // @25
                                    mask[u][v] = 1; // @26
                                    changed = true; // @27
                                }
                            }
                        }
                    }
                }
            }
        }
        for (int r = 0; r < m; ++r) { // @35
            for (int c = 0; c < n; ++c) { // @36
                if (mask[r][c] == 1) { // @37
                    image[r][c] = color; // @38
                }
            }
        }
        return image; // @42
    }
};
%%
auto a=in.grid();
in.check(!a.empty() && a.size()<=5 && a[0].size()<=5,"图像尺寸无效。");
for(auto row:a) for(int x:row) in.range(x,0,99);
int r=in.range(in.num(),0,a.size()-1), c=in.range(in.num(),0,a[0].size()-1);
int k=in.range(in.num(),0,99);
return s.floodFill(a,r,c,k);
