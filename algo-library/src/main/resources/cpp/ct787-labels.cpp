class Solution {
public:
    vector<string> trulyMostPopular(vector<string>& labels, vector<int>& counts, vector<vector<int>>& pairs) { // @5
        int n = int(labels.size()); // @6
        vector<int> rep(n); // @7
        for (int i = 0; i < n; ++i) { // @8
            rep[i] = i; // @9
        }
        for (int round = 0; round < n; ++round) { // @11
            for (const auto& p : pairs) { // @12
                int low = min(rep[p[0]], rep[p[1]]); // @13
                rep[p[0]] = low; // @14
                rep[p[1]] = low; // @15
            }
        }
        vector<int> sum(n); // @18
        for (int i = 0; i < n; ++i) { // @19
            int root = rep[i]; // @20
            sum[root] += counts[i]; // @21
        }
        vector<string> out; // @23
        for (int i = 0; i < n; ++i) { // @24
            if (sum[i] > 0) { // @25
                string row = labels[i] + "(" + to_string(sum[i]) + ")"; // @26
                out.push_back(row); // @27
            }
        }
        return out; // @30
    }
};
%%
auto a=in.words();auto w=in.ints();auto t=in.words();
set<string> all(a.begin(),a.end());
in.check(!a.empty() && a.size()==w.size() && a.size()==all.size() && t.size()%2==0 && t.size()<=32,"输入长度无效。");
all.insert(t.begin(),t.end());vector<string> labels(all.begin(),all.end());
in.check(labels.size()<=12,"名字过多。");
for(auto x:labels)in.check(regex_match(x,regex("[a-zA-Z]{1,12}")),"名字无效。");
vector<int> counts(labels.size());vector<vector<int>> pairs(t.size()/2,vector<int>(2));
for(size_t i=0;i<w.size();i++)counts[lower_bound(labels.begin(),labels.end(),a[i])-labels.begin()]=in.range(w[i],1,10000000);
for(size_t i=0;i<t.size();i++)pairs[i/2][i%2]=lower_bound(labels.begin(),labels.end(),t[i])-labels.begin();
return s.trulyMostPopular(labels,counts,pairs);
