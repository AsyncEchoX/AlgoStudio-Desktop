class Solution {
public:
    int breakfastNumber(vector<int>& staple, vector<int>& drinks, int x) { // @5
        int n = int(drinks.size()); // @6
        int total = 0; // @7
        sort(staple.begin(),staple.end()); // @8
        sort(drinks.begin(),drinks.end()); // @9
        int j = n - 1; // @10
        for (int price : staple) { // @11
            while (j >= 0 && price + drinks[j] > x) { // @12
                j -= 1; // @13
            }
            total = (total + j + 1) % 1000000007; // @15
        }
        return total; // @17
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=32,"数据尺寸无效。");
for(int x:a) in.range(x,1,100);
auto b=in.ints();
in.check(int(b.size())>=1 && int(b.size())<=32,"数据尺寸无效。");
for(int x:b) in.range(x,1,100);
int x=in.range(in.num(),1,200);
return s.breakfastNumber(a,b,x);
