class Solution {
public:
    vector<int> addNegabinary(const vector<int>& arr1, const vector<int>& arr2) { // @5
        int m = int(arr1.size()); // @6
        int n = int(arr2.size()); // @7
        int size = max(m, n) + 2; // @8
        vector<int> digits(size); // @9
        int first = size; // @10
        int i = m - 1; // @11
        int j = n - 1; // @12
        int carry = 0; // @13
        while (i >= 0 || j >= 0 || carry != 0) { // @14
            int value = carry; // @15
            if (i >= 0) { // @16
                value += arr1[i]; // @17
                --i; // @18
            }
            if (j >= 0) { // @20
                value += arr2[j]; // @21
                --j; // @22
            }
            --first; // @24
            digits[first] = value & 1; // @25
            carry = (value - digits[first]) / -2; // @26
        }
        while (first + 1 < size && digits[first] == 0) { // @28
            ++first; // @29
        }
        return vector<int>(digits.begin() + first, digits.end()); // @31
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,48);
for(int z:a) in.range(z,0,1);
auto b=in.ints(); in.range(int(b.size()),1,48);
for(int z:b) in.range(z,0,1);
in.check((a.size()==1||a[0]==1)&&(b.size()==1||b[0]==1),"禁止前导零。");
return s.addNegabinary(a, b);
