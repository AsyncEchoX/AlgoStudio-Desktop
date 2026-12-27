class Solution {
public:
    vector<int> sortArray(vector<int>& a) { // @5
        for (int end = int(a.size()) - 1; end > 0; --end) { // @6
            bool changed = false; // @7
            for (int j = 0; j < end; ++j) { // @8
                if (a[j] > a[j + 1]) { // @9
                    int tmp = a[j]; // @10
                    a[j] = a[j + 1]; // @11
                    a[j + 1] = tmp; // @12
                    changed = true; // @13
                }
            }
            if (!changed) break; // @16
        }
        return a; // @18 原数组已排好，按值返回时从引用参数 a 复制出一个 vector
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 80, "最多演示 80 项");
return s.sortArray(a);
