class Solution {
public:
    vector<int> sortArray(vector<int>& a) { // @5
        for (int i = 1; i < int(a.size()); ++i) { // @6
            int key = a[i], j = i; // @7
            while (j > 0 && a[j - 1] > key) { // @8
                a[j] = a[j - 1]; // @9
                --j; // @10
            }
            a[j] = key; // @12
        }
        return a; // @14 原数组已排好，按值返回时从引用参数 a 复制出一个 vector
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 80, "最多演示 80 项");
return s.sortArray(a);
