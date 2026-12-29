class Solution {
public:
    int countRoutes(const vector<int>& locations, int start, int finish, int fuel) { // @5
        int n = int(locations.size()); // @6
        int mod = 1000000007; // @7
        int distance = abs(locations[finish] - locations[start]); // @8
        if (distance > fuel) { // @9
            return 0; // @10
        }
        int sign = locations[finish] >= locations[start] ? 1 : -1; // @12
        int source = sign * locations[start]; // @13
        int goal = sign * locations[finish]; // @14
        vector<int> x(n); // @15
        for (int i = 0; i < n; ++i) { // @16
            x[i] = sign * locations[i]; // @17
        }
        sort(x.begin(), x.end()); // @19
        int budget = (fuel - distance) / 2; // @20
        unordered_map<int, int> diag; // @21
        int answer = 0; // @22
        for (int b = 0; b <= budget; ++b) { // @23
            int right = 0; // @24
            for (int i = n - 1; i >= 0; --i) { // @25
                int key = b - x[i]; // @26
                int left = diag.count(key) ? diag.at(key) : 0; // @27
                int stop = x[i] == goal ? 1 : 0; // @28
                int ways = (left + right + stop) % mod; // @29
                if (x[i] == source) { // @30
                    answer = ways; // @31
                }
                diag[key] = (left + ways) % mod; // @33
                right = (right + ways) % mod; // @34
            }
        }
        return answer; // @37
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),2,20);
for(int z:a) in.range(z,1,1000000000);
int b=in.range(in.num(),0,19);
int c=in.range(in.num(),0,19);
int d=in.range(in.num(),0,200);
in.range(b,0,int(a.size())-1); in.range(c,0,int(a.size())-1); in.check(set<int>(a.begin(),a.end()).size()==a.size(),"元素不能重复。");
return s.countRoutes(a, b, c, d);
