class Solution {
public:
    vector<int> simulate(int n,const vector<vector<int>>& ops) { // @5
        vector<int> data(n); // @6
        int size = 0; // @7
        vector<int> out; // @8
        vector<int> add(n); // @9
        for (const auto& p : ops) { // @10
            if (p[0] == 1) { // @11
                if (size < n) { // @12
                    data[size] = p[1]; // @13
                    size++; // @14
                }
            } else if (p[0] == 0) { // @16
                int value = -1; // @17
                if (size > 0) { // @18
                    size--; // @19
                    value = data[size]+add[size]; // @20
                    if (size > 0) { // @21
                        add[size-1] += add[size]; // @22
                    }
                    add[size] = 0; // @24
                }
                out.push_back(value); // @26
            } else { // @27
                int m = min(size,p[1]); // @28
                if (m > 0) { // @29
                    add[m-1] += p[2]; // @30
                }
            }
        }
        return out; // @34
    }
};
%%
int n=in.range(in.num(),1,40);
auto ops=in.grid();
in.check(ops.size()<=60,"至多 60 条操作。");
for(const auto& p:ops) in.check(p.size()==3 && p[0]>=0 && p[0]<=2 && p[1]>=0 && p[1]<=1000 && p[2]>=0 && p[2]<=100 && (p[0]!=0 || p[1]==0) && (p[0]==2 || p[2]==0) && (p[0]==0 || p[1]>0),"操作参数无效。");
return s.simulate(n,ops);
