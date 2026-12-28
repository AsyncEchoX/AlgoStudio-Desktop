class Solution {
public:
    double findMedianSortedArrays(vector<int>& a, vector<int>& b) { // @5
        int n = int(a.size()) + int(b.size()); // @6
        long long low = kth(a, b, (n + 1) / 2); // @7
        long long high = n % 2 == 1 ? low : kth(a, b, n / 2 + 1); // @8
        return (low + high) / 2.0; // @9
    }
    int kth(vector<int>& a, vector<int>& b, int k) { // @11
        int i = 0, j = 0; // @12
        while (i < int(a.size()) && j < int(b.size()) && k > 1) { // @13
            int x = min(int(a.size()) - 1, i + k / 2 - 1); // @14
            int y = min(int(b.size()) - 1, j + k / 2 - 1); // @15
            if (a[x] <= b[y]) { // @16
                k -= x - i + 1; // @17
                i = x + 1; // @18
            } else { // @19
                k -= y - j + 1; // @20
                j = y + 1; // @21
            }

        }
        int value = i == int(a.size()) ? b[j+k-1] : j == int(b.size()) ? a[i+k-1] : min(a[i], b[j]); // @25
        return value; // @26
    }
};
%%
auto a = in.ints();
auto b = in.ints();
in.check(!a.empty() || !b.empty(), "不能同时为空");
in.check(is_sorted(a.begin(),a.end()) && is_sorted(b.begin(),b.end()), "两个数组均需非递减");
return s.findMedianSortedArrays(a, b);
