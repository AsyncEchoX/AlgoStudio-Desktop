class Solution {
public:
    vector<vector<int>> kClosest(vector<vector<int>>& points, int k) { // @5
        int n = int(points.size()); // @6
        priority_queue<array<int,3>> heap; // @7
        for (const auto& p : points) { // @8
            int d = p[0] * p[0] + p[1] * p[1]; // @9
            heap.push({d,p[0],p[1]}); // @10
            if (int(heap.size()) > k) { // @11
                heap.pop(); // @12
            }
        }
        vector<vector<int>> out(k, vector<int>(2)); // @15
        for (int i = k - 1; i >= 0; --i) { // @16
            auto key = heap.top(); heap.pop(); // @17
            out[i][0] = key[1]; // @18
            out[i][1] = key[2]; // @19
        }
        return out; // @21
    }
};
%%
auto a=in.grid();
in.check(!a.empty() && a.size()<=20 && a[0].size()==2,"坐标格式无效。");
for(auto p:a) for(int x:p) in.range(x,-100,100);
return s.kClosest(a,in.range(in.num(),1,a.size()));
