class Solution {
public:
    int minSumOfLengths(const vector<int>& arr, int target) { // @5
        int n = int(arr.size()); // @6
        int best = n + 1; // @7
        vector<int> prefix(n + 1); // @8
        unordered_map<int, int> index; // @9
        index[0] = 0; // @10
        for (int i = 0; i < n; ++i) { // @11
            prefix[i + 1] = prefix[i] + arr[i]; // @12
            index[prefix[i + 1]] = i + 1; // @13
        }
        vector<int> pre(n + 1); // @15
        vector<int> suf(n + 1); // @16
        pre[0] = n + 1; // @17
        suf[n] = n + 1; // @18
        for (int i = 1; i <= n; ++i) { // @19
            int start = index.count(prefix[i] - target) ? index.at(prefix[i] - target) : -1; // @20
            pre[i] = pre[i - 1]; // @21
            if (start >= 0) { // @22
                pre[i] = min(pre[i], i - start); // @23
            }
        }
        for (int i = n - 1; i >= 0; --i) { // @26
            int end = index.count(prefix[i] + target) ? index.at(prefix[i] + target) : -1; // @27
            suf[i] = suf[i + 1]; // @28
            if (end >= 0) { // @29
                suf[i] = min(suf[i], end - i); // @30
            }
            best = min(best, pre[i] + suf[i]); // @32
        }
        if (best > n) { // @34
            return -1; // @35
        }
        return best; // @37
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,1,1000);
int b=in.range(in.num(),1,100000000);
return s.minSumOfLengths(a, b);
