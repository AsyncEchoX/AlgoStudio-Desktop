class Solution {
public:
    vector<int> largestDivisibleSubset(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> a = nums; // @7
        sort(a.begin(), a.end()); // @8
        int limit = 1 << n; // @9
        int best = 0; // @10
        int chosen = 0; // @11
        for (int mask = 1; mask < limit; ++mask) { // @12
            int size = popcount(unsigned(mask)); // @13
            if (size > best) { // @14
                bool valid = true; // @15
                for (int i = 0; i < n; ++i) { // @16
                    if ((mask & (1 << i)) != 0) { // @17
                        for (int j = i + 1; j < n; ++j) { // @18
                            if ((mask & (1 << j)) != 0 && a[j] % a[i] != 0) { // @19
                                valid = false; // @20
                                break; // @21
                            }
                        }
                    }
                    if (!valid) { // @25
                        break; // @26
                    }
                }
                if (valid) { // @29
                    chosen = mask; // @30
                    best = size; // @31
                }
            }
        }
        vector<int> answer(best); // @35
        int pos = 0; // @36
        for (int i = 0; i < n; ++i) { // @37
            if ((chosen & (1 << i)) != 0) { // @38
                answer[pos] = a[i]; // @39
                ++pos; // @40
            }
        }
        return answer; // @43
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,12);
for(int z:a) in.range(z,1,2000000000);
in.check(set<int>(a.begin(),a.end()).size()==a.size(),"元素不能重复。");
return s.largestDivisibleSubset(a);
