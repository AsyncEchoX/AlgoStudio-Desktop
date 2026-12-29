class Solution {
public:
    vector<int> sortArrayByParityII(vector<int>& a) { // @5
        vector<int> out(a.size()); // @6
        vector<int> pos{0, 1}; // @7
        for (int x : a) { // @8
            int p = x % 2; // @9
            out[pos[p]] = x; // @10
            pos[p] += 2; // @11
        }
        return out; // @13
    }
};
%%
auto a=in.ints();
int odd=0;
for(int x:a) odd+=in.range(x,0,1000)%2;
in.check(a.size()<=32 && 2*odd==int(a.size()),"长度至多 32，奇偶各半。");
return s.sortArrayByParityII(a);
