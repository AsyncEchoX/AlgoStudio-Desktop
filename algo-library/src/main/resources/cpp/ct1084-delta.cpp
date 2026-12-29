class Solution {
public:
    int maxAliveYear(vector<int>& birth,vector<int>& death) { // @5
        int best=0; // @6
        int answer=1900; // @7
        vector<int> diff(102); // @8
        for (int i=0;i<int(birth.size());i++) { // @9
            int begin=birth[i]-1900; // @10
            int end=death[i]-1900+1; // @11
            diff[begin]++; // @12
            diff[end]--; // @13
        }
        int alive=0; // @15
        for (int year=1900;year<=2000;year++) { // @16
            int i=year-1900; // @17
            alive+=diff[i]; // @18
            if (alive>best) { // @19
                best=alive; // @20
                answer=year; // @21
            }
        }
        return answer; // @24
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=40,"数量应为 1 至 40 项。");
for(int x:a) in.range(x,1900,2000);
auto b=in.ints();
in.check(int(b.size())>=1 && int(b.size())<=40,"数量应为 1 至 40 项。");
for(int x:b) in.range(x,1900,2000);
in.check(a.size()==b.size(),"两行需要等长。"); for(size_t i=0;i<a.size();i++) in.check(a[i]<=b[i],"出生不能晚于死亡。"); return s.maxAliveYear(a,b);
