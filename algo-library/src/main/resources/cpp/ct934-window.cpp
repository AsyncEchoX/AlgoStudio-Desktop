class Solution {
public:
    int maxTurbulenceSize(const vector<int>& arr) { // @5
        int n = int(arr.size()); // @6
        int best = 1; // @7
        int left = 0; // @8
        int prev = 0; // @9
        for (int i = 1; i < n; ++i) { // @10
            int sign = (arr[i] > arr[i - 1]) - (arr[i] < arr[i - 1]); // @11
            if (sign == 0) { // @12
                left = i; // @13
            } else { // @14
                if (sign == prev) { // @15
                    left = i - 1; // @16
                }
            }
            prev = sign; // @19
            best = max(best, i - left + 1); // @20
        }
        return best; // @22
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,0,1000000000);
return s.maxTurbulenceSize(a);
