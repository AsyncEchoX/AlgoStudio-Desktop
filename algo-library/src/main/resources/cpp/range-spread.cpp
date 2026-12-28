class Solution {
public:
    vector<int> searchRange(vector<int>& a, int target) { // @5
        int lo = 0, hi = int(a.size()) - 1; // @6
        while (lo <= hi) { // @7
            int mid = lo + (hi - lo) / 2; // @8
            if (a[mid] < target) { // @9
                lo = mid + 1; // @10
            } else if (a[mid] > target) { // @11
                hi = mid - 1; // @12
            } else { // @13
                int left = mid, right = mid; // @14
                while (left > 0 && a[left - 1] == target) { // @15
                    left--; // @16
                }
                while (right + 1 < int(a.size()) && a[right + 1] == target) { // @18
                    right++; // @19
                }
                return {left, right}; // @21
            }
        }
        return {-1, -1}; // @24
    }
};
%%
auto a = in.ints();
in.check(is_sorted(a.begin(), a.end()), "二分需要非递减数组");
return s.searchRange(a, in.num());
