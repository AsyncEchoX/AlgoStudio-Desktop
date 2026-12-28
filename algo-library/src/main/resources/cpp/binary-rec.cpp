class Solution {
public:
    int search(vector<int>& a, int target) { // @5
        int pos = lower(a, target, 0, int(a.size())); // @6
        return pos < int(a.size()) && a[pos] == target ? pos : -1; // @7
    }
    int lower(vector<int>& a, int target, int lo, int hi) { // @9
        if (lo == hi) { // @10
            return lo; // @11
        }
        int mid = lo + (hi - lo) / 2; // @13
        int pos; // @14
        if (a[mid] < target) { // @15
            pos = lower(a, target, mid + 1, hi); // @16
        } else { // @17
            pos = lower(a, target, lo, mid); // @18
        }
        return pos; // @20
    }
};
%%
auto a = in.ints();
in.check(is_sorted(a.begin(), a.end()), "二分查找需要非递减数组");
return s.search(a, in.num());
