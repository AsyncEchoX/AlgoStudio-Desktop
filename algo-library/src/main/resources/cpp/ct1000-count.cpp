class Solution {
public:
    vector<int> relativeSortArray(vector<int>& a,const vector<int>& b) { // @5
        int n = a.size(); // @6
        map<int,int> freq; // @7
        for (int x:a) { // @8
            freq[x]++; // @9
        }
        int p = 0; // @11
        for (int x:b) { // @12
            int count = freq.at(x); freq.erase(x); // @13
            for (int j=0;j<count;j++) { // @14
                a[p] = x; // @15
                p++; // @16
            }
        }
        for (const auto& item:freq) { // @19
            int x = item.first; // 取出本组的数值。
            int count = item.second; // @20
            for (int j=0;j<count;j++) { // @21
                a[p] = x; // @22
                p++; // @23
            }
        }
        return a; // @26
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=40,"数量应为 1 至 40 项。");
for(int x:a) in.range(x,0,1000);
auto b=in.ints();
set<int> keys(a.begin(),a.end());
in.check(!b.empty(),"第二行不能为空。");
for(int y:b)in.check(keys.erase(y)>0,"次序表须由原数组中的互异值组成。");
return s.relativeSortArray(a,b);
