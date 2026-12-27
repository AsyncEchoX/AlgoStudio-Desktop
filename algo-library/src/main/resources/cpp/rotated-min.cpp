class Solution {
public:
    int findMin(const vector<int>& a) { // @5
        int left = 0, right = int(a.size()); // @6
        int end = a.back(); // @7
        while (left < right) { // @8
            int mid = left + (right - left) / 2; // @9
            if (a[mid] > end) left = mid + 1; else right = mid; // @10
        }
        return a[left]; // @12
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
in.check(!a.empty(), "最小值至少需要一项");
return s.findMin(a);
