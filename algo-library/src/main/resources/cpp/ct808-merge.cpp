class Solution {
public:
    int findLengthOfShortestSubarray(const vector<int>& arr) { // @5
        int n = int(arr.size()); // @6
        int right = n - 1; // @7
        while (right > 0 && arr[right - 1] <= arr[right]) { // @8
            --right; // @9
        }
        if (right == 0) { // @11
            return 0; // @12
        }
        int best = right; // @14
        for (int left = 0; left < n; ++left) { // @15
            if (left > 0 && arr[left] < arr[left - 1]) { // @16
                break; // @17
            }
            while (right < n && arr[right] < arr[left]) { // @19
                ++right; // @20
            }
            int removed = right - left - 1; // @22
            best = min(best, removed); // @23
        }
        return best; // @25
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,0,1000000000);
return s.findLengthOfShortestSubarray(a);
