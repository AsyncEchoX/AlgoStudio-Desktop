class Solution {
public:
    int reversePairs(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> a = nums; // @7
        vector<int> tmp(n); // @8
        int width = 1; // @9
        int total = 0; // @10
        while (width < n) { // @11
            int l = 0; // @12
            while (l < n) { // @13
                int mid = min(n, l + width); // @14
                int r = min(n, mid + width); // @15
                int p = mid; // @16
                for (int i = l; i < mid; ++i) { // @17
                    while (p < r && a[i] > 2LL * a[p]) { // @18
                        ++p; // @19
                    }
                    total += p - mid; // @21
                }
                int x = l; // @23
                int y = mid; // @24
                for (int k = l; k < r; ++k) { // @25
                    if (x < mid && (y >= r || a[x] <= a[y])) { // @26
                        tmp[k] = a[x]; // @27
                        ++x; // @28
                    } else { // @29
                        tmp[k] = a[y]; // @30
                        ++y; // @31
                    }
                }
                l = r; // @34
            }
            vector<int> old = move(a); // @36
            a = move(tmp); // @37
            tmp = move(old); // @38
            width *= 2; // @39
        }
        return total; // @41
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,100);
return s.reversePairs(a);
