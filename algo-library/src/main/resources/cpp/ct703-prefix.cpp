class Solution {
public:
    int breakfastNumber(vector<int>& staple, vector<int>& drinks, int x) { // @5
        int n = int(drinks.size()); // @6
        int total = 0; // @7
        vector<int> freq(101); // @8
        for (int i = 0; i < n; ++i) { // @9
            freq[drinks[i]] += 1; // @10
        }
        for (int p = 1; p < 101; ++p) { // @12
            freq[p] += freq[p - 1]; // @13
        }
        for (int price : staple) { // @15
            int limit = max(0, min(100, x - price)); // @16
            total = (total + freq[limit]) % 1000000007; // @17
        }
        return total; // @19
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
