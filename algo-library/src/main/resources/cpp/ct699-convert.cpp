class Solution {
public:
    vector<int> addNegabinary(const vector<int>& arr1, const vector<int>& arr2) { // @5
        int m = int(arr1.size()); // @6
        int n = int(arr2.size()); // @7
        int size = max(m, n) + 2; // @8
        vector<int> digits(size); // @9
        int first = size; // @10
        long long a = 0; // @11
        long long b = 0; // @12
        for (int i = 0; i < m; ++i) { // @13
            a = -2 * a + arr1[i]; // @14
        }
        for (int j = 0; j < n; ++j) { // @16
            b = -2 * b + arr2[j]; // @17
        }
        long long value = a + b; // @19
        while (value != 0 || first == size) { // @20
            --first; // @21
            digits[first] = int(value & 1); // @22
            value = (value - digits[first]) / -2; // @23
        }
        return vector<int>(digits.begin() + first, digits.end()); // @25
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,48);
for(int z:a) in.range(z,0,1);
auto b=in.ints(); in.range(int(b.size()),1,48);
for(int z:b) in.range(z,0,1);
in.check((a.size()==1||a[0]==1)&&(b.size()==1||b[0]==1),"禁止前导零。");
return s.addNegabinary(a, b);
