class Solution {
public:
    void rotate(vector<int>& a, int k) { // @5
        int n = int(a.size()); // @6
        if (n == 0) { // @7
            return; // @8
        }
        k %= n; // @10
        if (k == 0) { // @11
            return; // @12
        }
        reverse(a, 0, n - 1); // @14
        reverse(a, 0, k - 1); // @15
        reverse(a, k, n - 1); // @16
        return; // @17
    }
private:
    void reverse(vector<int>& a, int l, int r) { // @20
        while (l < r) { // @21
            int x = a[l]; // @22
            a[l] = a[r]; // @23
            a[r] = x; // @24
            ++l; // @25
            --r; // @26
        }
        return; // @28
    }
};
%%
auto a = in.ints();
int k = in.num();
in.check(k >= 0, "轮转次数应为非负整数");
s.rotate(a, k);
return a;
