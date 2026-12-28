class Solution {
public:
    string largestNumber(const vector<int>& nums) { // @5
        int n = int(nums.size()), width = 0; // @6
        vector<string> a(n); // @7
        for (int i = 0; i < n; i++) { // @8
            a[i] = to_string(nums[i]); // @9
            width = max(width, int(a[i].size())); // @10
        }
        for (int k = 2 * width - 1; k >= 0; k--) { // @12
            int next[10] = {}; // @13
            for (const string& s : a) { // @14
                int d = s[k % s.size()] - '0'; // @15
                next[d]++; // @16
            }
            int offset = 0; // @18
            for (int d = 9; d >= 0; d--) { // @19
                int count = next[d]; // @20
                next[d] = offset; // @21
                offset += count; // @22
            }
            vector<string> sorted(n); // @24
            for (const string& s : a) { // @25
                int d = s[k % s.size()] - '0'; // @26
                sorted[next[d]++] = s; // @27
            }
            a = move(sorted); // @29
        }
        if (a[0] == "0") { // @31
            return "0"; // @32
        }
        string out; // @34
        for (const string& s : a) { // @35
            out += s; // @36
        }
        return out; // @38
    }
};
%%
auto a=in.ints();
in.check(!a.empty()&&a.size()<=100,"输入 1 到 100 个整数");
for(int x:a) in.range(x,0,1000000000);
return s.largestNumber(a);
