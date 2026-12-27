class Solution {
public:
    void merge(vector<int>& a, int m, const vector<int>& b, int n) { // @5
        int i = m - 1, j = n - 1, k = m + n - 1; // @6
        while (j >= 0) { // @7
            bool takeA = i >= 0 && a[i] > b[j]; // @8
            a[k--] = takeA ? a[i--] : b[j--]; // @9
        }
        return; // @11
    }
};
%%
auto a = in.ints();
auto b = in.ints();
in.check(is_sorted(a.begin(),a.end()) && is_sorted(b.begin(),b.end()), "两组数据均应非递减");
int m = int(a.size()), n = int(b.size());
a.resize(m + n);
s.merge(a, m, b, n);
return a;
