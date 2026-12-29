class Solution {
public:
    vector<int> frequencySort(vector<int>& a) { // @5
        unordered_map<int,int> freq; // @6
        for (int x:a) { // @7
            freq[x]++; // @8
        }
        vector<int> order = a; // @10
        sort(order.begin(),order.end(),[&](int x,int y){return pair{freq.at(x),-x}<pair{freq.at(y),-y};}); // @11
        for (int i=0;i<int(order.size());i++) { // @12
            a[i] = order[i]; // @13
        }
        return a; // @15
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=40,"数量应为 1 至 40 项。");
for(int x:a) in.range(x,-100,100);
return s.frequencySort(a);
