class Solution {
public:
    int bestSeqAtIndex(const vector<int>& height, const vector<int>& weight) { // @5
        int n = int(height.size()); // @6
        vector<int> order(n); // @7
        for (int i = 0; i < n; ++i) { // @8
            order[i] = i; // @9
        }
        stable_sort(order.begin(), order.end(), [&](int a, int b) { return height[a] != height[b] ? height[a] < height[b] : weight[a] > weight[b]; }); // @11
        vector<int> tails(n); // @12
        int size = 0; // @13
        for (int p = 0; p < n; ++p) { // @14
            int i = order[p]; // @15
            int lo = 0; // @16
            int hi = size; // @17
            while (lo < hi) { // @18
                int mid = (lo + hi) / 2; // @19
                if (tails[mid] < weight[i]) { // @20
                    lo = mid + 1; // @21
                } else { // @22
                    hi = mid; // @23
                }
            }
            tails[lo] = weight[i]; // @26
            if (lo == size) { // @27
                ++size; // @28
            }
        }
        return size; // @31
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,40);
for(int z:a) in.range(z,1,1000000);
auto b=in.ints(); in.range(int(b.size()),1,40);
for(int z:b) in.range(z,1,1000000);
in.check(a.size()==b.size(),"身高和体重必须等长。");
return s.bestSeqAtIndex(a, b);
