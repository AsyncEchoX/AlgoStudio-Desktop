class Solution {
public:
    int bound; // @5
    vector<int> before; // @6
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
        before = blacklist; // @17
        sort(before.begin(),before.end()); // @18
        int size = int(before.size()); // @19
        for (int i = 0; i < size; ++i) { // @20
            before[i] -= i; // @21
        }
    }
    int decode(int ticket) { // @24
        int lo = 0; // @25
        int hi = int(before.size()); // @26
        while (lo < hi) { // @27
            int mid = (lo + hi) / 2; // @28
            if (before[mid] <= ticket) { // @29
                lo = mid + 1; // @30
            }
            else { // @32
                hi = mid; // @33
            }
        }
        return ticket + lo; // @36
    }
    vector<int> simulate(int n, vector<int>& blacklist, vector<int>& tickets) { // @38
        int t = int(tickets.size()); // @39
        prepare(n,blacklist); // @40
        vector<int> out(t); // @41
        for (int i = 0; i < t; ++i) { // @42
            out[i] = decode(tickets[i]); // @43
        }
        return out; // @45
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
