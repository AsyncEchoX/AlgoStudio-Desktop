class Solution {
public:
    void merge(vector<int>& a, int m, const vector<int>& b, int n) { // @5
        vector<int> left(a.begin(), a.begin()+m); // @6
        int i = 0, j = 0; // @7
        for (int w = 0; w < m + n; w++) { // @8
            bool takeLeft = j == n || (i < m && left[i] <= b[j]); // @9
            a[w] = takeLeft ? left[i++] : b[j++]; // @10
        }
        return; // @12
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
