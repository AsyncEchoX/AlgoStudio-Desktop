class Solution {
public:
    int maxChunksToSorted(const vector<int>& arr) { // @5
        int n = int(arr.size()); // @6
        vector<int> low(n); // @7
        low[n - 1] = arr[n - 1]; // @8
        for (int i = n - 2; i >= 0; --i) { // @9
            low[i] = min(arr[i], low[i + 1]); // @10
        }
        int high = arr[0]; // @12
        int count = 1; // @13
        for (int i = 1; i < n; ++i) { // @14
            if (high <= low[i]) { // @15
                ++count; // @16
            }
            high = max(high, arr[i]); // @18
        }
        return count; // @20
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,100);
for(int z:a) in.range(z,0,100000000);
return s.maxChunksToSorted(a);
