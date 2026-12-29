class Solution {
public:
    int maxDotProduct(const vector<int>& nums1, const vector<int>& nums2) { // @5
        int m = int(nums1.size()); // @6
        int n = int(nums2.size()); // @7
        vector<int> tree(n + 1); // @8
        int best = -100000000; // @9
        for (int i = 0; i < m; ++i) { // @10
            for (int j = n; j >= 1; --j) { // @11
                int prior = 0; // @12
                int x = j - 1; // @13
                while (x > 0) { // @14
                    prior = max(prior, tree[x]); // @15
                    x -= x & -x; // @16
                }
                int score = prior + nums1[i] * nums2[j - 1]; // @18
                best = max(best, score); // @19
                x = j; // @20
                while (x <= n) { // @21
                    tree[x] = max(tree[x], score); // @22
                    x += x & -x; // @23
                }
            }
        }
        return best; // @27
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,40);
for(int z:a) in.range(z,-1000,1000);
auto b=in.ints(); in.range(int(b.size()),1,40);
for(int z:b) in.range(z,-1000,1000);
return s.maxDotProduct(a, b);
