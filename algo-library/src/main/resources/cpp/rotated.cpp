class Solution {
public:
    int search(const vector<int>& a, int target) { // @5
        int left = 0, right = int(a.size()); // @6
        while (left < right) { // @7
            int mid = left + (right - left) / 2; // @8
            if (a[mid] == target) { // @9
                return mid; // @10
            }
            bool keepLeft; // @12
            if (a[left] <= a[mid]) { // @13
                keepLeft = a[left] <= target && target < a[mid]; // @14
            } else { // @15
                keepLeft = !(a[mid] < target && target <= a[right - 1]); // @16
            }
            if (keepLeft) right = mid; else left = mid + 1; // @18
        }
        return -1; // @20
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
