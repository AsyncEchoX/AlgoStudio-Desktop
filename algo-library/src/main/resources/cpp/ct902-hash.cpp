class Solution {
public:
    int numFactoredBinaryTrees(const vector<int>& arr) { // @5
        int n = int(arr.size()); // @6
        vector<int> a = arr; // @7
        sort(a.begin(), a.end()); // @8
        int mod = 1000000007; // @9
        long long total = 0; // @10
        vector<long long> ways(n); // @11
        unordered_map<int, int> index; // @12
        for (int i = 0; i < n; ++i) { // @13
            ways[i] = 1; // @14
            for (int j = 0; j < i; ++j) { // @15
                if (a[i] % a[j] == 0) { // @16
                    int right = a[i] / a[j]; // @17
                    if (index.count(right)) { // @18
                        int k = index.at(right); // @19
                        ways[i] = (ways[i] + ways[j] * ways[k]) % mod; // @20
                    }
                }
            }
            index[a[i]] = i; // @24
            total = (total + ways[i]) % mod; // @25
        }
        return int(total); // @27
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,48);
for(int z:a) in.range(z,2,1000000000);
in.check(set<int>(a.begin(),a.end()).size()==a.size(),"元素不能重复。");
return s.numFactoredBinaryTrees(a);
