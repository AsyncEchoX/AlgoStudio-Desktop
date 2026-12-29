class Solution {
public:
    bool validMountainArray(const vector<int>& arr) { // @5
        int n = int(arr.size()); // @6
        int l = 0; // @7
        int r = n - 1; // @8
        while (l + 1 < n && arr[l + 1] > arr[l]) { // @9
            ++l; // @10
        }
        while (r > 0 && arr[r - 1] > arr[r]) { // @12
            --r; // @13
        }
        bool moved = l > 0 && r < n - 1; // @15
        return moved && l == r; // @16
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,100);
for(int z:a) in.range(z,0,10000);
return s.validMountainArray(a);
