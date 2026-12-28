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
        int pivot = a[l + (r - l) / 2]; // @13
        int i = l, j = r; // @14
        while (i <= j) { // @15
            while (a[i] < pivot) i++; // @16
            while (a[j] > pivot) j--; // @17
            if (i <= j) { // @18
                int temp = a[i]; // @19
                a[i] = a[j]; // @20
                a[j] = temp; // @21
                i++; // @22
                j--; // @23
            }
        }
        quick(a, l, j); // @26
        quick(a, i, r); // @27
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 96, "最多演示 96 项");
return s.sortArray(a);
