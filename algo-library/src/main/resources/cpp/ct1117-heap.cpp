class Solution {
public:
    int minimumDeviation(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        priority_queue<int> heap; // @7
        int low = 2100000000; // @8
        for (int i = 0; i < n; ++i) { // @9
            int x = nums[i]; // @10
            if (x % 2 == 1) { // @11
                x *= 2; // @12
            }
            heap.push(x); // @14
            low = min(low, x); // @15
        }
        int best = 2100000000; // @17
        bool more = true; // @18
        while (more) { // @19
            int high = heap.top(); heap.pop(); // @20
            best = min(best, high - low); // @21
            more = high % 2 == 0; // @22
            if (more) { // @23
                high /= 2; // @24
                low = min(low, high); // @25
                heap.push(high); // @26
            }
        }
        return best; // @29
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),2,48);
for(int z:a) in.range(z,1,1000000000);
return s.minimumDeviation(a);
