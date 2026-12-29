class Solution {
public:
    int pathSum(const vector<int>& a) { // @5
        int total = 0; // @6
        int n = int(a.size()); // @7
        vector<int> leaves(16); // @8
        for (int i = n-1; i >= 0; i--) { // @9
            int d = a[i]/100; // @10
            int p = a[i]/10%10; // @11
            int id = (1 << (d-1))+p-1; // @12
            int value = a[i]%10; // @13
            if (leaves[id] == 0) { // @14
                leaves[id] = 1; // @15
            }
            total += leaves[id]*value; // @17
            leaves[id/2] += leaves[id]; // @18
        }
        return total; // @20
    }
};
%%
auto a=in.ints();
in.check(a.size()>=1 && a.size()<=15,"需要 1 至 15 项。");
int last=0;
bool have[32]{};
have[0]=true;
for(int x:a){in.range(x,110,489);
int d=x/100,p=x/10%10,id=(1<<(d-1))+p-1;
in.check(p>=1 && p<=(1<<(d-1)) && id>last && have[id/2],"位置无效、重复、乱序或缺少父节点。");
have[id]=true;
last=id;} return s.pathSum(a);
