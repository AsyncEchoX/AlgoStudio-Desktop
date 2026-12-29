class Solution {
public:
    string smallestStringWithSwaps(const string& s,const vector<vector<int>>& pairs) { // @5
        int n = s.size(); // @6
        string out = s; // @7
        vector<int> parent(n); // @8
        fill(parent.begin(),parent.end(),-1); // @9
        for (const auto& e:pairs) { // @10
            int a = visit(parent,e[0]); // @11
            int b = visit(parent,e[1]); // @12
            if (a!=b) { // @13
                if (parent[a]>parent[b]) { // @14
                    int tmp = a; // @15
                    a = b; // @16
                    b = tmp; // @17
                }
                parent[a] += parent[b]; // @19
                parent[b] = a; // @20
            }
        }
        vector<vector<int>> freq(n,vector<int>(26)); // @23
        for (int i=0;i<n;i++) { // @24
            int r = visit(parent,i); // @25
            freq[r][s[i]-'a']++; // @26
        }
        for (int i=0;i<n;i++) { // @28
            int r = visit(parent,i); // @29
            int k = 0; // @30
            while (freq[r][k]==0) { // @31
                k++; // @32
            }
            out[i] = char('a'+k); // @34
            freq[r][k]--; // @35
        }
        return out; // @37
    }
    int visit(vector<int>& parent,int x) { // @39
        int start = x; // @40
        while (parent[x]>=0) { // @41
            int p = parent[x]; // @42
            if (parent[p]>=0) { // @43
                parent[x] = parent[p]; // @44
            }
            x = parent[x]; // @46
        }
        return x; // @48
    }
};
%%
auto a=in.line();
in.check(int(a.size())>=1 && a.size()<=20 && all_of(a.begin(),a.end(),[](char ch){return ch>='a' && ch<='z';}),"请输入长度为 1 至 20 的小写字母串。");
auto pairs=in.grid();
in.check(pairs.size()<=32,"至多 32 对交换。");
for(auto& e:pairs){
    in.check(e.size()==2,"每对两个下标。");
    for(int v:e) in.range(v,0,int(a.size())-1);
}
return s.smallestStringWithSwaps(a,pairs);
