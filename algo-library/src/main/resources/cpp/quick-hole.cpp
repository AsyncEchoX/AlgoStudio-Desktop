class Solution {
public:
    vector<int> sortArray(vector<int>& a) { // @5
        quick(a, 0, int(a.size()) - 1); // @6
        return a; // @7
    }
    void quick(vector<int>& a, int l, int r) { // @9
        if (l >= r) { // @10
            return; // @11
        }
        int pivot = a[l], i = l, j = r; // @13
        while (i < j) { // @14
            while (i < j && a[j] >= pivot) j--; // @15
            a[i] = a[j]; // @16
            while (i < j && a[i] <= pivot) i++; // @17
            a[j] = a[i]; // @18
        }
        a[i] = pivot; // @20
        quick(a, l, i - 1); // @21
        quick(a, i + 1, r); // @22
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 96, "最多演示 96 项");
return s.sortArray(a);
