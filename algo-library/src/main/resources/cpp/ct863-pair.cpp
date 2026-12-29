class Solution {
public:
    vector<string> processingTime(vector<vector<int>>& events) { // @5
        int n = int(events.size()); // @6
        vector<long long> total(33); // @7
        vector<int> count(33); // @8
        for (int i = 0; i < n; ++i) { // @9
            auto p = events[i]; // @10
            int m = p[0]; // @11
            if (p[2] == 0) { // @12
                for (auto& q : events) { // @13
                    if (q[0] == m && q[1] == p[1] && q[2] == 1) { // @14
                        total[m] += q[3] - p[3]; // @15
                        count[m] += 1; // @16
                        break; // @17
                    }
                }
            }
        }
        vector<string> out; // @22
        for (int m = 0; m < 33; ++m) { // @23
            int k = count[m]; // @24
            if (k > 0) { // @25
                long long ms = (total[m] + k / 2) / k; // @26
                string frac = to_string(1000 + ms % 1000).substr(1); // @27
                string row = to_string(m) + " " + to_string(ms / 1000) + "." + frac; // @28
                out.push_back(row); // @29
            }
        }
        return out; // @32
    }
};
%%
auto a=in.grid();
in.check(int(a.size())>=0 && int(a.size())<=32 && (int(a.size())==0 || int(a[0].size())==4),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,0,2147483647);

for(auto& x:a){in.range(x[0],0,32);in.range(x[2],0,1);int cnt=0;for(auto& y:a)if(y[0]==x[0] && y[1]==x[1]){cnt++;if(&y!=&x)in.check(x[2]!=y[2] && (x[2]==0?x[3]<y[3]:x[3]>y[3]),"进程时序无效。");}in.check(cnt==2,"事件未成对。");}




return s.processingTime(a);
