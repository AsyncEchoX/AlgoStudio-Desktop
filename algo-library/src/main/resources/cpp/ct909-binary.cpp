class Solution {
public:
    vector<vector<int>> rects; // @5
    vector<long long> ends; // @6
    long long total = 0; // @7
    Solution() = default; // @8
    Solution(const vector<vector<int>>& boxes) { prepare(boxes); } // @9
    vector<int> pick() { // @10
        static thread_local mt19937_64 engine(random_device{}()); // 首次调用时用系统随机源初始化引擎。
        long long ticket = uniform_int_distribution<long long>(1,total)(engine); // @11
        return visit(ticket); // @12
    }
    vector<vector<int>> simulate(const vector<vector<int>>& boxes,const vector<int>& tickets) { // @14
        prepare(boxes); // @15
        vector<vector<int>> out; // @16
        for (int ticket:tickets) { // @17
            auto point = visit(ticket); // @18
            out.push_back(point); // @19
        }
        return out; // @21
    }
    void prepare(const vector<vector<int>>& boxes) { // @23
        rects = boxes; // @24
        total = 0; // @25
        ends.resize(boxes.size()); // @26
        for (int i=0;i<int(boxes.size());i++) { // @27
            const auto& b = boxes[i]; // @28
            long long size = (b[2]-b[0]+1LL)*(b[3]-b[1]+1LL); // @29
            total += size; // @30
            ends[i] = total; // @31
        }
    }
    vector<int> visit(long long ticket) { // @34
        int i = 0; // @35
        int r = int(ends.size())-1; // @36
        while (i<r) { // @37
            int m = (i+r)/2; // @38
            if (ends[m]<ticket) { // @39
                i = m+1; // @40
            } else { // @41
                r = m; // @42
            }
        }
        long long offset = ticket-1; // @45
        if (i>0) { // @46
            offset -= ends[i-1]; // @47
        }
        const auto& b = rects[i]; // @49
        int width = b[2]-b[0]+1; // @50
        int x = b[0]+int(offset%width); // @51
        int y = b[1]+int(offset/width); // @52
        return {x,y}; // @53
    }
};
%%
auto boxes=in.grid();
auto tickets=in.ints();
in.check(boxes.size()>=1 && boxes.size()<=12 && tickets.size()<=24,"矩形 1 至 12 个，票号至多 24 个。");
int limit=0;
for(int i=0;i<boxes.size();i++){ auto& a=boxes[i];
in.check(a.size()==4 && a[0]<=a[2] && a[1]<=a[3],"矩形需给出左下与右上坐标。");
for(int v:a) in.range(v,-1000,1000);
limit+=(a[2]-a[0]+1)*(a[3]-a[1]+1);
for(int k=0;k<i;k++){ auto& b=boxes[k];
in.check(a[2]<b[0] || b[2]<a[0] || a[3]<b[1] || b[3]<a[1],"矩形不能共享整点。");
} } for(int v:tickets) in.range(v,1,limit);
return s.simulate(boxes,tickets);
