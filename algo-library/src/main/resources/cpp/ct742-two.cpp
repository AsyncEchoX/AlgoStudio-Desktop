class Solution {
public:
    int maxProduct(const vector<int>& a) { // @5
        int first = 0, second = 0; // @6
        for (int x : a) { // @7
            if (x > first) { // @8
                second = first; // @9
                first = x; // @10
            } else { // @11
                second = max(second,x); // @12
            }
        }
        return (first-1)*(second-1); // @15
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=2 && int(a.size())<=40,"数量应为 2 至 40 项。");
for(int x:a) in.range(x,1,1000);
return s.maxProduct(a);
