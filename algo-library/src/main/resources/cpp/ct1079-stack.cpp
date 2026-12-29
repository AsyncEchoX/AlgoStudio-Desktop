class Solution {
public:
    int maxChunksToSorted(const vector<int>& arr) { // @5
        int n = int(arr.size()); // @6
        vector<int> stack(n); // @7
        int top = 0; // @8
        for (int i = 0; i < n; ++i) { // @9
            int x = arr[i]; // @10
            int high = x; // @11
            if (top > 0 && stack[top - 1] > x) { // @12
                high = stack[top - 1]; // @13
                while (top > 0 && stack[top - 1] > x) { // @14
                    --top; // @15
                }
            }
            stack[top] = high; // @18
            ++top; // @19
        }
        return top; // @21
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,100);
for(int z:a) in.range(z,0,100000000);
return s.maxChunksToSorted(a);
