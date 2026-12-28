class Solution {
public:
    int search(vector<int>& a, int target) { // @5
        for (int i = 0; i < int(a.size()); i++) { // @6
            if (a[i] == target) { // @7
                return i; // @8
            }
        }
        return -1; // @11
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
