class Solution {
public:
    int removeDuplicates(vector<int>& a) { // @5
        int k = 0; // @6
        for (int read = 0; read < int(a.size()); ++read) { // @7
            if (k == 0 || a[read] != a[k - 1]) { // @8
                a[k++] = a[read]; // @9
            }
        }
        return k; // @12
    }
};
%%
auto a = in.ints();
in.check(is_sorted(a.begin(), a.end()), "输入必须非递减");
a.resize(s.removeDuplicates(a));
return a;
