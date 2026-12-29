class Solution {
public:
    int superPow(int a, const vector<int>& b) { // @5
        int n = int(b.size()); // @6
        int base = a % 1337; // @7
        int ans = 1; // @8
        vector<int> power(10); // @9
        power[0] = 1; // @10
        for (int d = 1; d < 10; ++d) { // @11
            power[d] = power[d - 1] * base % 1337; // @12
        }
        for (int i = 0; i < n; ++i) { // @14
            int square = ans * ans % 1337; // @15
            int fourth = square * square % 1337; // @16
            int eighth = fourth * fourth % 1337; // @17
            int tenth = eighth * square % 1337; // @18
            ans = tenth * power[b[i]] % 1337; // @19
        }
        return ans; // @21
    }
};
%%
int a=in.range(in.num(),1,2147483647);
auto b=in.ints(); in.range(int(b.size()),1,40);
for(int z:b) in.range(z,0,9);
in.range(b[0],1,9);
return s.superPow(a, b);
