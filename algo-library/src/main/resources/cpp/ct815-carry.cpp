class Solution {
public:
    vector<int> addToArrayForm(vector<int>& num, int k) { // @5

        vector<int> out; // @7
        int i = int(num.size())-1; // @8
        while (i>=0 || k>0) { // @9
            if (i>=0) { // @10
                k += num[i]; // @11
                i--; // @12
            }
            out.push_back(k%10); // @14
            k /= 10; // @15
        }
        reverse(out.begin(),out.end()); // @17
        return out; // @18
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=40,"数量应为 1 至 40 项。");
for(int x:a) in.range(x,0,9);
in.check(a.size()==1 || a[0]!=0,"不得含有前导零。"); return s.addToArrayForm(a,in.range(in.num(),0,10000));
