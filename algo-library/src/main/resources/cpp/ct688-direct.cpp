class Solution {
public:
    vector<int> simulate(int n,const vector<vector<int>>& ops) { // @5
        vector<int> data(n); // @6
        int size = 0; // @7
        vector<int> out; // @8
        for (const auto& p : ops) { // @9
            if (p[0] == 1) { // @10
                if (size < n) { // @11
                    data[size] = p[1]; // @12
                    size++; // @13
                }
            } else if (p[0] == 0) { // @15
                int value = -1; // @16
                if (size > 0) { // @17
                    size--; // @18
                    value = data[size]; // @19
                }
                out.push_back(value); // @21
            } else { // @22
                int m = min(size,p[1]); // @23
                for (int i = 0; i < m; i++) { // @24
                    data[i] += p[2]; // @25
                }
            }
        }
        return out; // @29
    }
};
%%
int n=in.range(in.num(),1,40);
auto ops=in.grid();
in.check(ops.size()<=60,"至多 60 条操作。");
for(const auto& p:ops) in.check(p.size()==3 && p[0]>=0 && p[0]<=2 && p[1]>=0 && p[1]<=1000 && p[2]>=0 && p[2]<=100 && (p[0]!=0 || p[1]==0) && (p[0]==2 || p[2]==0) && (p[0]==0 || p[1]>0),"操作参数无效。");
return s.simulate(n,ops);
