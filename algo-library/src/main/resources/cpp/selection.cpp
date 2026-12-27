class Solution {
public:
    vector<int> sortArray(vector<int>& a) { // @5
        for (int i = 0; i + 1 < int(a.size()); ++i) { // @6
            int min = i; // @7
            for (int j = i + 1; j < int(a.size()); ++j) { // @8
                if (a[j] < a[min]) { // @9
                    min = j; // @10
                }
            }
            if (min != i) { // @13
                int x = a[i]; // @14
                a[i] = a[min]; // @15
                a[min] = x; // @16
            }
        }
        return a; // @19 原数组已排好，按值返回时从引用参数 a 复制出一个 vector
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 80, "最多演示 80 项");
return s.sortArray(a);
