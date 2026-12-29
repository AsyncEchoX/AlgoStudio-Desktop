class Solution {
public:
    vector<string> findItinerary(const vector<vector<string>>& tickets) { // @5
        int n = int(tickets.size()); // @6
        vector<string> path{"JFK"}; // @7
        map<string,vector<string>> flights; // @8
        for (const auto& pair : tickets) { // @9
            flights[pair[0]].push_back(pair[1]); // @10
        }
        vector<string> airports; for (auto& entry : flights) airports.push_back(entry.first); // @12
        for (const auto& airport : airports) { // @13
            sort(flights[airport].rbegin(),flights[airport].rend()); // @14
        }
        vector<string> out; // @16
        while (!path.empty()) { // @17
            string here = path.back(); // @18
            auto& edges = flights[here]; // @19
            if (edges.empty()) { // @20
                out.push_back(path.back()); path.pop_back(); // @21
            }
            else { // @23
                path.push_back(edges.back()); edges.pop_back(); // @24
            }
        }
        reverse(out.begin(),out.end()); // @27
        return out; // @28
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
