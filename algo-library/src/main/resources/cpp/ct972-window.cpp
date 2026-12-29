class Solution {
public:
    string lastPassenger(vector<int>& ids, vector<string>& names, vector<int>& weight, vector<int>& turn) { // @5
        int n = int(ids.size()); // @6
        int last = -1; // @7
        vector<int> order(n); // @8
        for (int i = 0; i < n; ++i) { // @9
            order[turn[i] - 1] = i; // @10
        }
        int used = 0; // @12
        for (int i : order) { // @13
            if (weight[i] > 1000 - used) { // @14
                break; // @15
            }
            used += weight[i]; // @17
            last = i; // @18
        }
        return names[last]; // @20
    }
};
%%
auto id=in.ints();auto names=in.words();auto w=in.ints(),t=in.ints();
in.check(int(id.size()) >= 1 && int(id.size()) <= 32 && int(id.size()) == int(names.size()) && int(id.size()) == int(w.size()) && int(id.size()) == int(t.size()),"四列长度无效。");
int n=int(id.size());in.check(set<int>(id.begin(),id.end()).size()==id.size() && set<int>(t.begin(),t.end()).size()==id.size(),"乘客编号或轮次重复。");
for(int i=0;i<n;i++)in.check(regex_match(names[i],regex("[a-zA-Z]{1,16}"))&&t[i]>=1&&t[i]<=n&&w[i]>0&&(t[i]!=1||w[i]<=1000),"乘客信息无效。");
return s.lastPassenger(id,names,w,t);
