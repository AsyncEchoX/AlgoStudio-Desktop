class Solution {
public:
    string findReplaceString(const string& s,const vector<int>& ix,const vector<string>& src,const vector<string>& dst) { // @5
        int n = s.size(); // @6
        vector<int> mark(n); // @7
        for (int i=0;i<int(ix.size());i++) { // @8
            int pos = ix[i]; // @9
            if (s.compare(pos,src[i].size(),src[i])==0) { // @10
                mark[pos] = i+1; // @11
            }
        }
        int p = 0; // @14
        string out; // @15
        while (p<n) { // @16
            int k = mark[p]-1; // @17
            if (k>=0) { // @18
                out += dst[k]; // @19
                p += src[k].size(); // @20
            } else { // @21
                out += s[p]; // @22
                p++; // @23
            }
        }
        return out; // @26
    }
};
%%
string a=in.line();
auto ix=in.ints();
auto src=in.words(),dst=in.words();
auto valid=[](const string& s,size_t n){return !s.empty() && s.size()<=n && all_of(s.begin(),s.end(),[](char c){return c>='a' && c<='z';});};
in.check(valid(a,50) && ix.size()<=15 && src.size()==ix.size() && dst.size()==ix.size(),"请检查原串与操作数量。");
vector<int> used(a.size());
for(int i=0;i<int(ix.size());i++){
    int at=in.range(ix[i],0,int(a.size())-1);
    in.check(valid(src[i],12) && valid(dst[i],12),"每个词含 1 至 12 个小写字母。");
    if(a.compare(at,src[i].size(),src[i])==0)for(int k=at;k<at+int(src[i].size());k++){
        in.check(!used[k],"实际匹配的范围不得重叠。");
        used[k]=1;
    }
}
return s.findReplaceString(a,ix,src,dst);
