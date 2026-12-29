class Solution {
public:
    int maxAliveYear(vector<int>& birth,vector<int>& death) { // @5
        int best=0; // @6
        int answer=1900; // @7
        sort(birth.begin(),birth.end()); // @8
        sort(death.begin(),death.end()); // @9
        int j=0; // @10
        for (int i=0;i<int(birth.size());i++) { // @11
            int year=birth[i]; // @12
            while (j<int(death.size()) && death[j]<year) { // @13
                j++; // @14
            }
            int alive=i+1-j; // @16
            if (alive>best) { // @17
                best=alive; // @18
                answer=year; // @19
            }
        }
        return answer; // @22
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
