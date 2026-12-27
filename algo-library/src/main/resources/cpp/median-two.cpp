class Solution {
public:
    double findMedianSortedArrays(span<const int> a, span<const int> b) { // @5 span 是原数组的只读视图，交换视图不移动元素
        if (a.size() > b.size()) { // @6 若第一个视图更长，交换两段视图，让二分在较短的一段上进行
            auto tmp = a; // @7 复制 a 的 span 视图，保存原数组的起点和长度
            a = b; // @8 让 a 描述较短的一段，不移动底层元素
            b = tmp; // @9 让 b 描述原来的长数组，两个数组中的元素均未复制
        }
        int m = int(a.size()), n = int(b.size()); // @11
        int half = (m + n + 1) / 2; // @12
        int left = 0, right = m + 1; // @13
        while (left < right) { // @14
            int i = left + (right - left) / 2; // @15
            int j = half - i; // @16
            if (i < m && j > 0 && a[i] < b[j - 1]) { // @17
                left = i + 1; // @18
            } else { // @19
                right = i; // @20
            }
        }
        int i = left, j = half - i; // @23
        long long aL = i == 0 ? LLONG_MIN : a[i - 1]; // @24
        long long bL = j == 0 ? LLONG_MIN : b[j - 1]; // @25
        long long low = max(aL, bL); // @26
        if ((m + n) % 2 == 1) { // @27
            return low; // @28
        }
        long long aR = i == m ? LLONG_MAX : a[i]; // @30
        long long bR = j == n ? LLONG_MAX : b[j]; // @31
        long long high = min(aR, bR); // @32
        return (low + high) / 2.0; // @33 先以 long long 相加，再做浮点除法
    }
};
%%
auto a = in.ints();
auto b = in.ints();
in.check(!a.empty() || !b.empty(), "不能同时为空");
in.check(is_sorted(a.begin(),a.end()) && is_sorted(b.begin(),b.end()), "两个数组均需非递减");
return s.findMedianSortedArrays(a, b);
