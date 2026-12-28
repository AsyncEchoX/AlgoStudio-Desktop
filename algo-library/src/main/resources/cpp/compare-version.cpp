class Solution {
public:
    int compareVersion(const string& x, const string& y) { // @5
        int i = 0, j = 0; // @6
        int m = int(x.size()), n = int(y.size()); // @7
        while (i < m || j < n) { // @8
            while (i < m && x[i] == '0') { // @9
                i++; // @10
            }
            while (j < n && y[j] == '0') { // @12
                j++; // @13
            }
            int a = i, b = j; // @15
            while (i < m && x[i] != '.') { // @16
                i++; // @17
            }
            while (j < n && y[j] != '.') { // @19
                j++; // @20
            }
            if (i - a != j - b) { // @22
                return i - a > j - b ? 1 : -1; // @23
            }
            for (int k = 0; k < i - a; k++) { // @25
                if (x[a + k] != y[b + k]) { // @26
                    return x[a + k] > y[b + k] ? 1 : -1; // @27
                }
            }
            if (i < m) i++; // @30
            if (j < n) j++; // @31
        }
        return 0; // @33
    }
};
%%
auto a=in.line(), b=in.line();
for(const auto& x:{a,b}) in.check(!x.empty() && x.size()<=120 && x.find_first_not_of(".0123456789")==string::npos && x.front()!='.' && x.back()!='.' && x.find("..")==string::npos,"版本号格式不合法");
return s.compareVersion(a,b);
