class Solution {
public:
    int maxTurbulenceSize(const vector<int>& arr) { // @5
        int n = int(arr.size()); // @6
        int best = 1; // @7
        int up = 1; // @8
        int down = 1; // @9
        for (int i = 1; i < n; ++i) { // @10
            if (arr[i] > arr[i - 1]) { // @11
                up = down + 1; // @12
                down = 1; // @13
            } else { // @14
                if (arr[i] < arr[i - 1]) { // @15
                    down = up + 1; // @16
                } else { // @17
                    down = 1; // @18
                }
                up = 1; // @20
            }
            best = max(best, max(up, down)); // @22
        }
        return best; // @24
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,0,1000000000);
return s.maxTurbulenceSize(a);
