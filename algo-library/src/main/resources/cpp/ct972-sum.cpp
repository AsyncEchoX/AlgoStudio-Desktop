class Solution {
public:
    string lastPassenger(vector<int>& ids, vector<string>& names, vector<int>& weight, vector<int>& turn) { // @5
        int n = int(ids.size()); // @6
        int last = -1; // @7
        for (int i = 0; i < n; ++i) { // @8
            long long total = 0; // @9
            for (int j = 0; j < n; ++j) { // @10
                if (turn[j] <= turn[i]) { // @11
                    total += weight[j]; // @12
                }
            }
            if (total <= 1000 && (last < 0 || turn[i] > turn[last])) { // @15
                last = i; // @16
            }
        }
        return names[last]; // @19
    }
};
%%
auto id=in.ints();auto names=in.words();auto w=in.ints(),t=in.ints();
in.check(int(id.size()) >= 1 && int(id.size()) <= 32 && int(id.size()) == int(names.size()) && int(id.size()) == int(w.size()) && int(id.size()) == int(t.size()),"四列长度无效。");
int n=int(id.size());in.check(set<int>(id.begin(),id.end()).size()==id.size() && set<int>(t.begin(),t.end()).size()==id.size(),"乘客编号或轮次重复。");
for(int i=0;i<n;i++)in.check(regex_match(names[i],regex("[a-zA-Z]{1,16}"))&&t[i]>=1&&t[i]<=n&&w[i]>0&&(t[i]!=1||w[i]<=1000),"乘客信息无效。");
return s.lastPassenger(id,names,w,t);
