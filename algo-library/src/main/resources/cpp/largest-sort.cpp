class Solution {
public:
    string largestNumber(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<string> parts(n); // @7
        vector<string> tmp(n); // @8
        for (int i = 0; i < n; i++) { // @9
            parts[i] = to_string(nums[i]); // @10
        }
        for (int w = 1; w < n; w *= 2) { // @12
            for (int l = 0; l < n; l += 2 * w) { // @13
                int mid = min(l + w, n), end = min(l + 2 * w, n); // @14
                int i = l, j = mid; // @15
                for (int k = l; k < end; k++) { // @16
                    bool takeLeft = j == end; // @17
                    if (i < mid && j < end) { // @18
                        string ab = parts[i] + parts[j]; // @19
                        string ba = parts[j] + parts[i]; // @20
                        takeLeft = ab >= ba; // @21
                    }
                    tmp[k] = takeLeft ? parts[i++] : parts[j++]; // @23
                }
            }
            auto old = move(parts); // @26
            parts = move(tmp); // @27
            tmp = move(old); // @28
        }
        if (parts[0] == "0") { // @30
            return "0"; // @31
        }
        string ans; // @33
        for (const string& part : parts) { // @34
            ans += part; // @35
        }
        return ans; // @37
    }
};
%%
auto a=in.ints();
in.check(!a.empty()&&a.size()<=100,"输入 1 到 100 个整数");
for(int x:a) in.range(x,0,1000000000);
return s.largestNumber(a);
