class Solution {
public:
    vector<double> underground(int n, vector<vector<int>>& ops) { // @5
        int m = int(ops.size()); // @6
        vector<int> origin(101); // @7
        vector<int> entered(101); // @8
        vector<double> out; // @9
        vector<long long> sum(n * n); // @10
        vector<int> count(n * n); // @11
        for (auto& p : ops) { // @12
            int x = p[1]; // @13
            int y = p[2]; // @14
            if (p[0] == 0) { // @15
                origin[x] = y; // @16
                entered[x] = p[3]; // @17
            }
            else { // @19
                if (p[0] == 1) { // @20
                    int duration = p[3] - entered[x]; // @21
                    int key = origin[x] * n + y; // @22
                    sum[key] += duration; // @23
                    count[key] += 1; // @24
                    origin[x] = -1; // @25
                }
                else { // @27
                    int key = x * n + y; // @28
                    double mean = 1.0 * sum[key] / count[key]; // @29
                    out.push_back(mean); // @30
                }
            }
        }
        return out; // @34
    }
};
%%
int n=in.range(in.num(),1,10);
auto a=in.grid();
in.check(int(a.size())>=0 && int(a.size())<=32 && (int(a.size())==0 || int(a[0].size())==4),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,0,2147483647);

int last=0;vector<vector<int>> active(101);vector<vector<bool>> done(n, vector<bool>(n));
for(auto& p:a){int op=in.range(p[0],0,2),x=p[1],y=in.range(p[2],0,n-1),t=p[3];


if(op==2){in.check(t==0&&x<n&&done[x][y],"查询路线无已完成记录。");continue;}


in.range(x,1,100);in.check(t>=last,"时间不能倒退。");last=t;


if(op==0){in.check(active[x].empty(),"重复进站。");active[x]=p;}


else{in.check(!active[x].empty()&&active[x][3]<t,"出站无效。");done[active[x][2]][y]=true;active[x].clear();}}


return s.underground(n,a);
