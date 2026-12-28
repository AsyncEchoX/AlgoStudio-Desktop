class Solution {
public:
    void merge(vector<int>& a, int m, const vector<int>& b, int n) { // @5
        for (int j = 0; j < n; j++) { // @6
            a[m + j] = b[j]; // @7
        }
        sort(a.begin(), a.end()); // @9
        return; // @10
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
