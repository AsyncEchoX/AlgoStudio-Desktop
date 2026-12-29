class Solution {
public:
    int largestValsFromLabels(const vector<int>& values, const vector<int>& labels, int numWanted, int useLimit) { // @5
        int n = int(values.size()); // @6
        int best = 0; // @7
        for (int mask = 0; mask < (1 << n); ++mask) { // @8
            if (popcount(unsigned(mask)) <= numWanted) { // @9
                unordered_map<int, int> used; // @10
                int sum = 0; // @11
                bool valid = true; // @12
                for (int i = 0; i < n; ++i) { // @13
                    if ((mask & (1 << i)) != 0) { // @14
                        int label = labels[i]; // @15
                        int count = used[label] + 1; // @16
                        if (count > useLimit) { // @17
                            valid = false; // @18
                            break; // @19
                        }
                        used[label] = count; // @21
                        sum += values[i]; // @22
                    }
                }
                if (valid) { // @25
                    best = max(best, sum); // @26
                }
            }
        }
        return best; // @30
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,10);
for(int z:a) in.range(z,0,20000);
auto b=in.ints(); in.range(int(b.size()),1,10);
for(int z:b) in.range(z,0,20000);
int c=in.range(in.num(),1,10);
int d=in.range(in.num(),1,10);
in.check(a.size()==b.size() && c<=int(a.size()) && d<=int(a.size()),"请检查标签数和名额。");
return s.largestValsFromLabels(a, b, c, d);
