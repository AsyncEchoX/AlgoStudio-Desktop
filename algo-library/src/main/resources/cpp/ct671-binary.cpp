class Solution {
public:
    int superPow(int a, const vector<int>& b) { // @5
        int n = int(b.size()); // @6
        int base = a % 1337; // @7
        int ans = 1; // @8
        vector<int> digits = b; // @9
        int first = 0; // @10
        while (first < n) { // @11
            int carry = 0; // @12
            for (int i = first; i < n; ++i) { // @13
                int x = carry * 10 + digits[i]; // @14
                digits[i] = x / 2; // @15
                carry = x % 2; // @16
            }
            if (carry == 1) { // @18
                ans = ans * base % 1337; // @19
            }
            base = base * base % 1337; // @21
            while (first < n && digits[first] == 0) { // @22
                ++first; // @23
            }
        }
        return ans; // @26
    }
};
%%
int a=in.range(in.num(),1,2147483647);
auto b=in.ints(); in.range(int(b.size()),1,40);
for(int z:b) in.range(z,0,9);
in.range(b[0],1,9);
return s.superPow(a, b);
