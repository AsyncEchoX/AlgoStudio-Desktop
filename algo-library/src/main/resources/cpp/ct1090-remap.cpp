class Solution {
public:
    int bound; // @5
    unordered_map<int,int> redirect; // @6
    Solution() = default; // @7
    Solution(int n, vector<int> blacklist) { // @8
        prepare(n, blacklist); // @9
    }
    int pick() { // @11
        static thread_local mt19937 engine(random_device{}()); int ticket = uniform_int_distribution<int>(0,bound-1)(engine); // @12
        return decode(ticket); // @13
    }
    void prepare(int n, vector<int> blacklist) { // @15
        bound = n - int(blacklist.size()); // @16
        redirect.clear(); // @17
        unordered_set<int> denied; // @18
        for (int x : blacklist) { // @19
            denied.insert(x); // @20
        }
        int tail = n - 1; // @22
        for (int x : blacklist) { // @23
            if (x < bound) { // @24
                while (denied.count(tail)) { // @25
                    tail -= 1; // @26
                }
                redirect[x] = tail; // @28
                tail -= 1; // @29
            }
        }
    }
    int decode(int ticket) { // @33
        return redirect.count(ticket) ? redirect.at(ticket) : ticket; // @34
    }
    vector<int> simulate(int n, vector<int>& blacklist, vector<int>& tickets) { // @36
        int t = int(tickets.size()); // @37
        prepare(n,blacklist); // @38
        vector<int> out(t); // @39
        for (int i = 0; i < t; ++i) { // @40
            out[i] = decode(tickets[i]); // @41
        }
        return out; // @43
    }
};
%%
int n=in.range(in.num(),1,1000000000);
auto b=in.ints();
in.check(int(b.size())>=0 && int(b.size())<=32,"数据尺寸无效。");
for(int x:b) in.range(x,0,n-1);
auto t=in.ints();
in.check(int(t.size())>=1 && int(t.size())<=32,"数据尺寸无效。");
for(int x:t) in.range(x,0,n-1);
in.check(int(b.size())<n&&set<int>(b.begin(),b.end()).size()==b.size(),"黑名单需互异且至少剩一个合法数。");for(int x:t)in.check(x<n-int(b.size()),"票号越界。");

return s.simulate(n,b,t);
