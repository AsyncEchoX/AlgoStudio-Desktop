class Solution {
public:
    int pathSum(const vector<int>& a) { // @5
        int total = 0; // @6
        int n = int(a.size()); // @7
        vector<int> sum(16); // @8
        vector<int> leaf(16); // @9
        for (int i = 0; i < n; i++) { // @10
            int d = a[i]/100; // @11
            int p = a[i]/10%10; // @12
            int id = (1 << (d-1))+p-1; // @13
            int value = a[i]%10; // @14
            sum[id] = sum[id/2]+value; // @15
            leaf[id] = true; // @16
            leaf[id/2] = false; // @17
        }
        for (int i = 1; i < 16; i++) { // @19
            if (leaf[i]) { // @20
                total += sum[i]; // @21
            }
        }
        return total; // @24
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
