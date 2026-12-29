class Solution {
public:
    vector<string> trulyMostPopular(vector<string>& labels, vector<int>& counts, vector<vector<int>>& pairs) { // @5
        int n = int(labels.size()); // @6
        vector<int> rep(n); // @7
        for (int i = 0; i < n; ++i) { // @8
            rep[i] = i; // @9
        }
        for (const auto& p : pairs) { // @11
            int a = p[0]; // @12
            while (rep[a] != a) { // @13
                a = rep[a]; // @14
            }
            int b = p[1]; // @16
            while (rep[b] != b) { // @17
                b = rep[b]; // @18
            }
            rep[max(a, b)] = min(a, b); // @20
        }
        vector<int> sum(n); // @22
        for (int i = 0; i < n; ++i) { // @23
            int root = rep[i]; // @24
            while (rep[root] != root) { // @25
                root = rep[root]; // @26
            }
            sum[root] += counts[i]; // @28
        }
        vector<string> out; // @30
        for (int i = 0; i < n; ++i) { // @31
            if (sum[i] > 0) { // @32
                string row = labels[i] + "(" + to_string(sum[i]) + ")"; // @33
                out.push_back(row); // @34
            }
        }
        return out; // @37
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
