class Solution {
public:
    vector<int> threeEqualParts(const vector<int>& arr) { // @5
        int n = int(arr.size()); // @6
        vector<int> ans = {-1, -1}; // @7
        int count = 0; // @8
        for (int i = 0; i < n; ++i) { // @9
            count += arr[i]; // @10
        }
        if (count == 0) { // @12
            ans[0] = 0; // @13
            ans[1] = 2; // @14
            return ans; // @15
        }
        if (count % 3 != 0) { // @17
            return ans; // @18
        }
        int target = count / 3; // @20
        vector<int> start(3); // @21
        int seen = 0; // @22
        for (int i = 0; i < n; ++i) { // @23
            if (arr[i] == 1) { // @24
                if (seen % target == 0) { // @25
                    start[seen / target] = i; // @26
                }
                ++seen; // @28
            }
        }
        int size = n - start[2]; // @31
        if (start[0] + size > start[1] || start[1] + size > start[2]) { // @32
            return ans; // @33
        }
        for (int d = 0; d < size; ++d) { // @35
            int bit = arr[start[2] + d]; // @36
            if (arr[start[0] + d] != bit || arr[start[1] + d] != bit) { // @37
                return ans; // @38
            }
        }
        ans[0] = start[0] + size - 1; // @41
        ans[1] = start[1] + size; // @42
        return ans; // @43
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),3,80);
for(int z:a) in.range(z,0,1);
return s.threeEqualParts(a);
