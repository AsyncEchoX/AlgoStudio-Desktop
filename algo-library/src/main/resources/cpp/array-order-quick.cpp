class Solution {
public:
    vector<int> sortArray(vector<int>& a) { // @5
        sort(a, 0, int(a.size())); // @6
        return a; // @7 原数组已排好，按值返回时从引用参数 a 复制出一个 vector
    }
    
private:
    void sort(vector<int>& a, int lo, int hi) { // @10
        if (hi - lo < 2) { // @11
            return; // @12
        }
        int pivot = a[lo + (hi - lo) / 2]; // @14
        int lt = lo, i = lo, gt = hi; // @15
        while (i < gt) { // @16
            if (a[i] < pivot) { // @17
                exchangeAt(a, lt, i); // @18
                ++lt; // @19
                ++i; // @20
            } else if (a[i] > pivot) { // @21
                --gt; // @22
                exchangeAt(a, i, gt); // @23
            } else { // @24
                ++i; // @25
            }
        }
        sort(a, lo, lt); // @28
        sort(a, gt, hi); // @29
        return; // @30
    }
    
    void exchangeAt(vector<int>& a, int i, int j) { // @33
        int tmp = a[i]; // @34
        a[i] = a[j]; // @35
        a[j] = tmp; // @36
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 96, "最多演示 96 项");
return s.sortArray(a);
