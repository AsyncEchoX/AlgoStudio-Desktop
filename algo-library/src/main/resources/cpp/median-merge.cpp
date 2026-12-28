class Solution {
public:
    double findMedianSortedArrays(vector<int>& a, vector<int>& b) { // @5
        int n = int(a.size()) + int(b.size()); // @6
        int i = 0, j = 0; // @7
        long long prev = 0, cur = 0; // @8
        for (int k = 0; k <= n / 2; k++) { // @9
            prev = cur; // @10
            bool fromA = j == int(b.size()) || (i < int(a.size()) && a[i] <= b[j]); // @11
            cur = fromA ? a[i++] : b[j++]; // @12
        }
        return n % 2 == 1 ? cur : (prev + cur) / 2.0; // @14
    }
};
%%
auto a = in.ints();
auto b = in.ints();
in.check(!a.empty() || !b.empty(), "不能同时为空");
in.check(is_sorted(a.begin(),a.end()) && is_sorted(b.begin(),b.end()), "两个数组均需非递减");
return s.findMedianSortedArrays(a, b);
