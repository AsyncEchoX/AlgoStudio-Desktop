class Solution {
public:
    int search(vector<int>& a, int target) { // @5
        int n = int(a.size()), lo = 0, hi = n - 1; // @6
        if (n == 0) { // @7
            return -1; // @8
        }
        while (lo < hi) { // @10
            int mid = lo + (hi - lo) / 2; // @11
            if (a[mid] > a[hi]) lo = mid + 1; // @12
            else hi = mid; // @13
        }
        int pivot = lo; // @15
        lo = 0; // @16
        hi = n - 1; // @17
        while (lo <= hi) { // @18
            int mid = lo + (hi - lo) / 2; // @19
            int pos = (pivot + mid) % n; // @20
            if (a[pos] == target) { // @21
                return pos; // @22
            }
            if (a[pos] < target) lo = mid + 1; // @24
            else hi = mid - 1; // @25
        }
        return -1; // @27
    }
};
%%
auto a = in.ints();
int drops = 0;
for (size_t i = 0; i < a.size(); ++i) {
    int next = a[(i + 1) % a.size()];
    drops += a[i] > next;
    in.check(a.size() <= 1 || a[i] != next, "旋转数组的元素应互异");
}
in.check(drops <= 1, "请提供严格递增数组的一次旋转");
return s.search(a, in.num());
