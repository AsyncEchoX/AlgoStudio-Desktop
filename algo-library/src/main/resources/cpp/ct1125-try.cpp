class Solution {
public:
    vector<int> threeEqualParts(const vector<int>& arr) { // @5
        int n = int(arr.size()); // @6
        vector<int> ans = {-1, -1}; // @7
        string buf; // @8
        for (int i = 0; i < n; ++i) { // @9
            buf += char('0' + arr[i]); // @10
        }
        string bits = buf; // @12
        for (int i = 0; i < n - 2; ++i) { // @13
            int x = 0; // @14
            while (x <= i && arr[x] == 0) { // @15
                ++x; // @16
            }
            string a = bits.substr(x, i + 1 - x); // @18
            for (int j = i + 2; j < n; ++j) { // @19
                int y = i + 1; // @20
                int z = j; // @21
                while (y < j && arr[y] == 0) { // @22
                    ++y; // @23
                }
                while (z < n && arr[z] == 0) { // @25
                    ++z; // @26
                }
                string b = bits.substr(y, j - y); // @28
                string c = bits.substr(z); // @29
                if (a == b && a == c) { // @30
                    ans[0] = i; // @31
                    ans[1] = j; // @32
                    return ans; // @33
                }
            }
        }
        return ans; // @37
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),3,80);
for(int z:a) in.range(z,0,1);
return s.threeEqualParts(a);
