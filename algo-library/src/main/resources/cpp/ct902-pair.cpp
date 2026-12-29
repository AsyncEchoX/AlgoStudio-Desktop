class Solution {
public:
    int numFactoredBinaryTrees(const vector<int>& arr) { // @5
        int n = int(arr.size()); // @6
        vector<int> a = arr; // @7
        sort(a.begin(), a.end()); // @8
        int mod = 1000000007; // @9
        long long total = 0; // @10
        vector<long long> ways(n); // @11
        for (int i = 0; i < n; ++i) { // @12
            ways[i] = 1; // @13
            int left = 0; // @14
            int right = i - 1; // @15
            while (left <= right) { // @16
                long long product = 1LL * a[left] * a[right]; // @17
                if (product < a[i]) { // @18
                    ++left; // @19
                } else { // @20
                    if (product == a[i]) { // @21
                        long long add = ways[left] * ways[right] % mod; // @22
                        if (left != right) { // @23
                            add *= 2; // @24
                        }
                        ways[i] = (ways[i] + add) % mod; // @26
                        ++left; // @27
                    }
                    --right; // @29
                }
            }
            total = (total + ways[i]) % mod; // @32
        }
        return int(total); // @34
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,48);
for(int z:a) in.range(z,2,1000000000);
in.check(set<int>(a.begin(),a.end()).size()==a.size(),"元素不能重复。");
return s.numFactoredBinaryTrees(a);
