class Solution {
public:
    void wiggleSort(vector<int>& nums) { // @5
        priority_queue<int, vector<int>, greater<int>> heap; // @6
        int n = int(nums.size()); // @7
        for (int x : nums) { // @8
            heap.push(x); // @9
        }
        for (int rank = 0; rank < n; ++rank) { // @11
            int dest = rank; // @12
            if (rank % 2 == 1 && rank + 1 < n) { // @13
                ++dest; // @14
            } else if (rank > 0 && rank % 2 == 0) { // @15
                --dest; // @16
            }
            nums[dest] = heap.top(); heap.pop(); // @18
        }
        return; // @20
    }
};
%%
auto a=in.ints();
in.range(int(a.size()),1,60);
s.wiggleSort(a);
return a;
