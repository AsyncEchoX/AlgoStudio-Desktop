class Solution {
public:
    bool sequenceReconstruction(vector<int>& nums, vector<vector<int>>& seq) { // @5
        int n = int(nums.size()); // @6
        vector<int> seen(n + 1); // @7
        vector<vector<int>> edge(n + 1, vector<int>(n + 1)); // @8
        vector<int> degree(n + 1); // @9
        for (auto& row : seq) { // @10
            int prev = 0; // @11
            for (int x : row) { // @12
                seen[x] = 1; // @13
                if (prev != 0) { // @14
                    if (edge[prev][x] == 0) { // @15
                        edge[prev][x] = 1; // @16
                        degree[x] += 1; // @17
                    }
                }
                prev = x; // @20
            }
        }
        for (int i = 0; i < n; ++i) { // @23
            int pick = 0; // @24
            for (int x = 1; x < n + 1; ++x) { // @25
                if (seen[x] == 1 && degree[x] == 0) { // @26
                    if (pick != 0) { // @27
                        return false; // @28
                    }
                    pick = x; // @30
                }
            }
            if (pick != nums[i]) { // @33
                return false; // @34
            }
            seen[pick] = 0; // @36
            for (int x = 1; x < n + 1; ++x) { // @37
                if (edge[pick][x] == 1) { // @38
                    degree[x] -= 1; // @39
                }
            }
        }
        return true; // @43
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
