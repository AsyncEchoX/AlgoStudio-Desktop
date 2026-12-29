class Solution {
public:
    int findRadius(const vector<int>& houses, const vector<int>& heaters) { // @5
        int n = int(houses.size()); // @6
        int m = int(heaters.size()); // @7
        vector<int> h = heaters; // @8
        sort(h.begin(), h.end()); // @9
        int radius = 0; // @10
        for (int i = 0; i < n; ++i) { // @11
            int x = houses[i]; // @12
            int left = 0; // @13
            int right = m; // @14
            while (left < right) { // @15
                int mid = left + (right - left) / 2; // @16
                if (h[mid] < x) { // @17
                    left = mid + 1; // @18
                } else { // @19
                    right = mid; // @20
                }
            }
            int distance = 1000000000; // @23
            if (left < m) { // @24
                distance = h[left] - x; // @25
            }
            if (left > 0) { // @27
                distance = min(distance, x - h[left - 1]); // @28
            }
            radius = max(radius, distance); // @30
        }
        return radius; // @32
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,40);
for(int z:a) in.range(z,1,1000000000);
auto b=in.ints(); in.range(int(b.size()),1,40);
for(int z:b) in.range(z,1,1000000000);
return s.findRadius(a, b);
