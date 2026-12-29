class Solution {
public:
    bool sequenceReconstruction(vector<int>& nums, vector<vector<int>>& seq) { // @5
        int n = int(nums.size()); // @6
        vector<int> seen(n + 1); // @7
        vector<int> pos(n + 1); // @8
        vector<int> link(n); // @9
        for (int i = 0; i < n; ++i) { // @10
            pos[nums[i]] = i; // @11
        }
        for (auto& row : seq) { // @13
            int prev = 0; // @14
            for (int x : row) { // @15
                seen[x] = 1; // @16
                if (prev != 0) { // @17
                    if (pos[prev] >= pos[x]) { // @18
                        return false; // @19
                    }
                    if (pos[prev] + 1 == pos[x]) { // @21
                        link[pos[prev]] = 1; // @22
                    }
                }
                prev = x; // @25
            }
        }
        for (int i = 0; i < n; ++i) { // @28
            if (seen[nums[i]] == 0) { // @29
                return false; // @30
            }
            if (i + 1 < n && link[i] == 0) { // @32
                return false; // @33
            }
        }
        return true; // @36
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=10,"数据尺寸无效。");
for(int x:a) in.range(x,1,10);
auto l=in.ints();
in.check(int(l.size())>=0 && int(l.size())<=16,"数据尺寸无效。");
for(int x:l) in.range(x,1,64);
auto b=in.ints();
in.check(int(b.size())>=0 && int(b.size())<=64,"数据尺寸无效。");
for(int x:b) in.range(x,1,10);
int n=int(a.size());in.check(int(set<int>(a.begin(),a.end()).size())==n&&accumulate(l.begin(),l.end(),0)==int(b.size()),"排列或长度无效。");
for(int x:a)in.range(x,1,n);for(int x:b)in.range(x,1,n);
vector<vector<int>> seq(l.size());int p=0;
for(int i=0;i<int(l.size());i++){seq[i].assign(b.begin()+p,b.begin()+p+l[i]);p+=l[i];}


return s.sequenceReconstruction(a,seq);
