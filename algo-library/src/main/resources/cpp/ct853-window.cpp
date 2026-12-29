class Solution {
public:
    int minSumOfLengths(const vector<int>& arr, int target) { // @5
        int n = int(arr.size()); // @6
        int best = n + 1; // @7
        vector<int> shortest(n + 1); // @8
        shortest[0] = n + 1; // @9
        int left = 0; // @10
        int sum = 0; // @11
        for (int right = 0; right < n; ++right) { // @12
            sum += arr[right]; // @13
            while (sum > target) { // @14
                sum -= arr[left]; // @15
                ++left; // @16
            }
            shortest[right + 1] = shortest[right]; // @18
            if (sum == target) { // @19
                int width = right - left + 1; // @20
                best = min(best, shortest[left] + width); // @21
                shortest[right + 1] = min(shortest[right], width); // @22
            }
        }
        if (best > n) { // @25
            return -1; // @26
        }
        return best; // @28
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,1,1000);
int b=in.range(in.num(),1,100000000);
return s.minSumOfLengths(a, b);
