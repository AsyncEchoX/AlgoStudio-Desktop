class Solution {
public:
    vector<string> findItinerary(const vector<vector<string>>& tickets) { // @5
        int n = int(tickets.size()); // @6
        vector<string> path{"JFK"}; // @7
        auto a = tickets; // @8
        sort(a.begin(),a.end()); // @9
        vector<int> used(n + 1); // @10
        vector<int> via(n + 1); // @11
        vector<int> cursor(n + 1); // @12
        int d = 0; // @13
        while (d >= 0 && d < n) { // @14
            if (cursor[d] == n) { // @15
                path.pop_back(); // @16
                d -= 1; // @17
                if (d >= 0) { // @18
                    used[via[d]] = 0; // @19
                }
            }
            else { // @22
                int i = cursor[d]; // @23
                cursor[d] += 1; // @24
                if (used[i] == 0 && a[i][0] == path[d]) { // @25
                    used[i] = 1; // @26
                    via[d] = i; // @27
                    path.push_back(a[i][1]); // @28
                    d += 1; // @29
                    cursor[d] = 0; // @30
                }
            }
        }
        return path; // @34
    }
};
%%
auto w=in.words();
in.check(w.size()>=2 && w.size()<=12 && w.size()%2==0,"需要成对机场。");
vector<vector<string>> t;
for(auto x:w) in.check(regex_match(x,regex("[A-Z]{3}")),"代码无效。");
for(size_t i=0;i<w.size();i+=2) t.push_back({w[i],w[i+1]});
auto a=s.findItinerary(t);
in.check(a.size()==t.size()+1,"没有完整行程。");
for(size_t i=1;i<a.size();i++){auto it=find(t.begin(),t.end(),vector<string>{a[i-1],a[i]});in.check(it!=t.end(),"没有完整行程。");t.erase(it);}
return a;
