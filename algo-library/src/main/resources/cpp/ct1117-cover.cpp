class Solution {
public:
    int minimumDeviation(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<pair<int,int>> items; // @7
        for (int i = 0; i < n; ++i) { // @8
            int x = nums[i]; // @9
            if (x % 2 == 1) { // @10
                x *= 2; // @11
            }
            while (x > 0) { // @13
                items.emplace_back(x, i); // @14
                if (x % 2 == 1) { // @15
                    x = 0; // @16
                } else { // @17
                    x /= 2; // @18
                }
            }
        }
        sort(items.begin(), items.end()); // @22
        int m = int(items.size()); // @23
        vector<int> freq(n); // @24
        int cover = 0; // @25
        int l = 0; // @26
        int best = 2100000000; // @27
        for (int r = 0; r < m; ++r) { // @28
            int id = items[r].second; // @29
            if (freq[id] == 0) { // @30
                ++cover; // @31
            }
            ++freq[id]; // @33
            while (cover == n) { // @34
                int width = items[r].first - items[l].first; // @35
                best = min(best, width); // @36
                int old = items[l].second; // @37
                --freq[old]; // @38
                if (freq[old] == 0) { // @39
                    --cover; // @40
                }
                ++l; // @42
            }
        }
        return best; // @45
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),2,48);
for(int z:a) in.range(z,1,1000000000);
return s.minimumDeviation(a);
