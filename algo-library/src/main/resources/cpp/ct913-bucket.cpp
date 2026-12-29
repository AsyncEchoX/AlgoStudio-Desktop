class Solution {
public:
    vector<int> frequencySort(vector<int>& a) { // @5
        unordered_map<int,int> freq; // @6
        for (int x:a) { // @7
            freq[x]++; // @8
        }
        int n = a.size(); // @10
        vector<vector<int>> groups; // @11
        for (int f=0;f<=n;f++) { // @12
            groups.emplace_back(); // @13
        }
        for (int x=100;x>=-100;x--) { // @15
            if (freq.count(x)) { // @16
                int f = freq.at(x); // @17
                groups[f].push_back(x); // @18
            }
        }
        int p = 0; // @21
        for (int f=1;f<=n;f++) { // @22
            for (int x:groups[f]) { // @23
                for (int k=0;k<f;k++) { // @24
                    a[p] = x; // @25
                    p++; // @26
                }
            }
        }
        return a; // @30
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=40,"数量应为 1 至 40 项。");
for(int x:a) in.range(x,-100,100);
return s.frequencySort(a);
