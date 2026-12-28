class Solution {
public:
    int search(vector<int>& a, int target) { // @5
        int lo = 0, hi = int(a.size()) - 1, answer = -1; // @6
        while (lo <= hi) { // @7
            int mid = lo + (hi - lo) / 2; // @8
            if (a[mid] < target) { // @9
                lo = mid + 1; // @10
            } else { // @11
                if (a[mid] == target) { // @12
                    answer = mid; // @13
                }
                hi = mid - 1; // @15
            }
        }
        return answer; // @18
    }
};
%%
auto a = in.ints();
in.check(is_sorted(a.begin(), a.end()), "二分查找需要非递减数组");
return s.search(a, in.num());
