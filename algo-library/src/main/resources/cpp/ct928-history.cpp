class Solution {
public:
    vector<double> underground(int n, vector<vector<int>>& ops) { // @5
        int m = int(ops.size()); // @6
        vector<int> origin(101); // @7
        vector<int> entered(101); // @8
        vector<double> out; // @9
        vector<int> src(m); // @10
        vector<int> dst(m); // @11
        vector<int> elapsed(m); // @12
        int used = 0; // @13
        for (auto& p : ops) { // @14
            int x = p[1]; // @15
            int y = p[2]; // @16
            if (p[0] == 0) { // @17
                origin[x] = y; // @18
                entered[x] = p[3]; // @19
            }
            else { // @21
                if (p[0] == 1) { // @22
                    int duration = p[3] - entered[x]; // @23
                    src[used] = origin[x]; // @24
                    dst[used] = y; // @25
                    elapsed[used] = duration; // @26
                    used += 1; // @27
                    origin[x] = -1; // @28
                }
                else { // @30
                    long long sum = 0; // @31
                    int count = 0; // @32
                    for (int i = 0; i < used; ++i) { // @33
                        if (src[i] == x && dst[i] == y) { // @34
                            sum += elapsed[i]; // @35
                            count += 1; // @36
                        }
                    }
                    double mean = 1.0 * sum / count; // @39
                    out.push_back(mean); // @40
                }
            }
        }
        return out; // @44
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
