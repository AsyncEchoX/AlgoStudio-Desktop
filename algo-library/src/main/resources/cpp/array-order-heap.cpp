class Solution {
public:
    vector<int> sortArray(vector<int>& a) { // @5
        for (int i = int(a.size()) / 2 - 1; i >= 0; --i) { // @6
            down(a, i, int(a.size())); // @7
        }
        for (int end = int(a.size()) - 1; end > 0; --end) { // @9
            exchangeAt(a, 0, end); // @10
            down(a, 0, end); // @11
        }
        return a; // @13 原数组已排好，按值返回时从引用参数 a 复制出一个 vector
    }
    
private:
    void down(vector<int>& a, int i, int size) { // @16
        while (2 * i + 1 < size) { // @17
            int child = 2 * i + 1; // @18
            if (child + 1 < size && a[child + 1] > a[child]) ++child; // @19
            if (a[i] >= a[child]) break; // @20
            exchangeAt(a, i, child); // @21
            i = child; // @22
        }
    }
    
    void exchangeAt(vector<int>& a, int i, int j) { // @26
        int v = a[i]; // @27
        a[i] = a[j]; // @28
        a[j] = v; // @29
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 80, "最多演示 80 项");
return s.sortArray(a);
