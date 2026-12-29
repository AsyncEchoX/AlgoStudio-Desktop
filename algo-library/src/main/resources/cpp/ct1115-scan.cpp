class Solution {
public:
    bool validMountainArray(const vector<int>& arr) { // @5
        int n = int(arr.size()); // @6
        int i = 0; // @7
        while (i + 1 < n && arr[i] < arr[i + 1]) { // @8
            ++i; // @9
        }
        if (i == 0 || i == n - 1) { // @11
            return false; // @12
        }
        while (i + 1 < n && arr[i] > arr[i + 1]) { // @14
            ++i; // @15
        }
        return i == n - 1; // @17
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,100);
for(int z:a) in.range(z,0,10000);
return s.validMountainArray(a);
