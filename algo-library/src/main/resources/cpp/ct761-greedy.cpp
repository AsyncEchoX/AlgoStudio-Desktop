class Solution {
public:
    int largestValsFromLabels(const vector<int>& values, const vector<int>& labels, int numWanted, int useLimit) { // @5
        int n = int(values.size()); // @6
        vector<int> order(n); // @7
        for (int i = 0; i < n; ++i) { // @8
            order[i] = i; // @9
        }
        stable_sort(order.begin(), order.end(), [&](int a, int b) { return values[a] > values[b]; }); // @11
        unordered_map<int, int> used; // @12
        int total = 0; // @13
        int chosen = 0; // @14
        for (int i : order) { // @15
            if (chosen == numWanted) { // @16
                break; // @17
            }
            int label = labels[i]; // @19
            int count = used[label]; // @20
            if (count < useLimit) { // @21
                total += values[i]; // @22
                used[label] = count + 1; // @23
                ++chosen; // @24
            }
        }
        return total; // @27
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
