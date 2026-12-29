class Solution {
public:
    vector<int> sortArray(vector<int>& a) { // @5
        vector<int> buf(a.size()); // @6
        sort(a, buf, 0, int(a.size())); // @7
        return a; // @8 原数组已排好，按值返回时从引用参数 a 复制出一个 vector
    }
    
private:
    void sort(vector<int>& a, vector<int>& buf, int lo, int hi) { // @11
        if (hi - lo < 2) { // @12
            return; // @13
        }
        int mid = lo + (hi - lo) / 2; // @15
        sort(a, buf, lo, mid); // @16
        sort(a, buf, mid, hi); // @17
        int i = lo, j = mid; // @18
        for (int k = lo; k < hi; ++k) { // @19
            bool left = j == hi || (i < mid && a[i] <= a[j]); // @20
            buf[k] = left ? a[i++] : a[j++]; // @21
        }
        for (int k = lo; k < hi; ++k) { // @23
            a[k] = buf[k]; // @24
        }
        return; // @26
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 80, "最多演示 80 项");
return s.sortArray(a);
