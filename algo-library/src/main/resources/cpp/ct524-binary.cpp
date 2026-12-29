class Solution {
public:
    int findKthPositive(vector<int>& arr, int k) { // @5
        int left = 0, right = int(arr.size()); // @6
        while (left < right) { // @7
            int mid = left + (right - left) / 2; // @8
            int missing = arr[mid] - mid - 1; // @9
            if (missing < k) { // @10
                left = mid + 1; // @11
            } else { // @12
                right = mid; // @13
            }
        }
        return k + left; // @16
    }
};
%%
auto a = in.ints();
in.range(int(a.size()),1,80);
for (int i=0;i<int(a.size());++i) {
    in.range(a[i],1,1000);
    in.check(i==0 || a[i]>a[i-1],"数组应严格递增。");
}
return s.findKthPositive(a,in.range(in.num(),1,1000));
