class Solution {
public:
    int findLengthOfShortestSubarray(const vector<int>& arr) { // @5
        int n = int(arr.size()); // @6
        vector<int> pre(n + 1); // @7
        vector<int> suf(n + 1); // @8
        pre[0] = 1; // @9
        suf[n] = 1; // @10
        for (int i = 0; i < n; ++i) { // @11
            if (i == 0 || arr[i - 1] <= arr[i]) { // @12
                pre[i + 1] = pre[i]; // @13
            }
            int j = n - 1 - i; // @15
            if (j == n - 1 || arr[j] <= arr[j + 1]) { // @16
                suf[j] = suf[j + 1]; // @17
            }
        }
        int lo = 0; // @20
        int hi = n - 1; // @21
        while (lo < hi) { // @22
            int mid = (lo + hi) / 2; // @23
            bool ok = false; // @24
            for (int i = 0; i <= n - mid; ++i) { // @25
                int j = i + mid; // @26
                bool join = i == 0 || j == n || arr[i - 1] <= arr[j]; // @27
                if (pre[i] == 1 && suf[j] == 1 && join) { // @28
                    ok = true; // @29
                    break; // @30
                }
            }
            if (ok) { // @33
                hi = mid; // @34
            } else { // @35
                lo = mid + 1; // @36
            }
        }
        return lo; // @39
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,0,1000000000);
return s.findLengthOfShortestSubarray(a);
