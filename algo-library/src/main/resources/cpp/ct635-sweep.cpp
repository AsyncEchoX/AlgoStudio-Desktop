class Solution {
public:
    int findRadius(const vector<int>& houses, const vector<int>& heaters) { // @5
        int n = int(houses.size()); // @6
        int m = int(heaters.size()); // @7
        vector<int> h = heaters; // @8
        sort(h.begin(), h.end()); // @9
        int radius = 0; // @10
        vector<int> a = houses; // @11
        sort(a.begin(), a.end()); // @12
        int j = 0; // @13
        for (int i = 0; i < n; ++i) { // @14
            int x = a[i]; // @15
            while (j + 1 < m && abs(h[j + 1] - x) <= abs(h[j] - x)) { // @16
                ++j; // @17
            }
            int distance = abs(h[j] - x); // @19
            radius = max(radius, distance); // @20
        }
        return radius; // @22
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,40);
for(int z:a) in.range(z,1,1000000000);
auto b=in.ints(); in.range(int(b.size()),1,40);
for(int z:b) in.range(z,1,1000000000);
return s.findRadius(a, b);
